#!/usr/bin/env python3
"""Toglie righe note da tutta la storia di un repository, con copia, verifica, pubblicazione e ancore.

Perché esiste. Quando il template toglie un dato da un file che propaga, la correzione arriva
nei file correnti dei progetti ma non nella loro storia: il 2026-12-03 il nome di un repository
aziendale, un dominio aziendale e una vecchia regola con caselle di lavoro, tolti dal template
settimane prima, stavano ancora nella storia di 28 repository personali, quasi tutti pubblici,
dove nessun controllo sui file correnti li vede (L-010 di un progetto istanziato). La sanatura di
due di quei repository, fatta a mano, ha mostrato il secondo problema: riscrivere la storia
cambia l'hash di ogni commit, e tutte le ancore delle schede (`last-verified-commit`) restano
agganciate a commit che non sono più antenati di HEAD, con `verifica-schede` che ferma `chiudi`
(L-011). Questo strumento fa le due cose insieme, un repository per volta e in modo ripetibile.

Che cosa fa. `prepara` lavora solo su copie: fa una copia mirror del repository nella cartella
di backup, ne fa una seconda e la riscrive con git-filter-repo, con le sostituzioni di un file
privato nel formato di `--replace-text` (`testo==>sostituto` oppure `regex:...==>...`), applicate
ai contenuti e ai messaggi di commit. Poi verifica che nella copia riscritta non resti nessuna
occorrenza, che il numero di commit e l'insieme di rami e tag siano invariati, e che la punta di
ogni ramo sia identica all'originale. L'ultima verifica è quella che conta: la sanatura serve
quando i file correnti sono già puliti, quindi una punta che cambia vuol dire che una
sostituzione tocca contenuto legittimo, per esempio un dominio nudo che il progetto cita a
ragione. Le sostituzioni vanno ancorate al contesto esatto della riga. Confrontare la punta con
le sostituzioni applicate a mano non basta, perché passa per costruzione anche con una regola
troppo larga: lo ha mostrato l'autotest alla prima stesura. Quando la punta deve cambiare di
proposito si dichiara con `--consenti-punta`, e allora ogni file cambiato deve coincidere con il
vecchio contenuto a cui si applicano le stesse sostituzioni. `pubblica`, che lancia il proprietario, controlla che il repository e
il remoto non siano cambiati dalla preparazione, spinge con forza i soli rami e tag che il
remoto già ha, riallinea la cartella di lavoro, toglie gli oggetti vecchi, verifica sul remoto e
rimappa le ancore delle schede con la commit-map; con `--committa-ancore` committa e spinge quel
solo cambiamento. `programma-rimozione` installa, nella cartella di Esecuzione automatica di
Windows, la rimozione delle copie al primo avvio dopo il numero di giorni dato, e soltanto per le
copie la cui pubblicazione è stata verificata.

Che cosa non fa. Non tocca un repository con modifiche tracciate aperte, con uno stash o con più
alberi di lavoro: il lavoro di un'altra sessione non si riscrive. Non vede i file binari, come
non li vede `--replace-text`. Non riscrive i cloni altrui: chi ne ha uno deve riclonare. Le copie
mirror contengono proprio ciò che si toglie, quindi la cartella di backup va scelta fuori dalle
cartelle sincronizzate. Il file delle sostituzioni contiene i valori reali e vive nel livello
privato del progetto che lancia la sanatura, mai in un file tracciato.

Uso:
  python sanatura-storia.py prepara --repo <repo> [--repo <repo> ...] --sostituzioni <file-privato> --backup <cartella>
  python sanatura-storia.py pubblica --repo <repo> --backup <cartella> [--committa-ancore]
  python sanatura-storia.py ancore --repo <repo> --mappa <cartella>/<nome-repo>/commit-map
  python sanatura-storia.py programma-rimozione --backup <cartella> [--giorni 30]
  python sanatura-storia.py --autotest

Codici: 0 riuscito, 1 riscontri o verifica fallita, 2 uso scorretto o prerequisito mancante.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

CAMPI_ANCORA = ("last-verified-commit", "generated-from-commit", "last-verified")
RIGA_ANCORA = re.compile(r"^(\s*(?:%s)\s*:\s*)([0-9a-f]{7,40})(\s*)$" % "|".join(CAMPI_ANCORA))
RIGA_RIFERIMENTO = re.compile(r"(Commit di riferimento:\s*)([0-9a-f]{7,40})")
MESSAGGIO_ANCORE = "Ancore delle schede rimappate dopo la sanatura della storia"


class Fermo(Exception):
    """Condizione che ferma un repository senza toccarlo."""


def git(cartella, *args, controlla=True, ingresso=None):
    p = subprocess.run(["git", "-C", str(cartella), *args], capture_output=True, input=ingresso)
    if controlla and p.returncode != 0:
        raise Fermo("git %s: %s" % (" ".join(args[:3]), p.stderr.decode("utf-8", "replace").strip()[:300]))
    return p.stdout.decode("utf-8", "replace").strip()


def leggi_sostituzioni(percorso):
    regole = []
    for n, riga in enumerate(Path(percorso).read_text(encoding="utf-8-sig").splitlines(), 1):
        if not riga.strip() or riga.lstrip().startswith("#"):
            continue
        sinistra, freccia, destra = riga.partition("==>")
        if not freccia:
            destra = "***REMOVED***"
        if sinistra.startswith("glob:"):
            raise Fermo("riga %d: le regole glob: non sono gestite dalla verifica" % n)
        if sinistra.startswith("regex:"):
            regole.append(("regex", re.compile(sinistra[6:].encode("utf-8")), destra.encode("utf-8")))
        else:
            if sinistra.startswith("literal:"):
                sinistra = sinistra[8:]
            regole.append(("testo", sinistra.encode("utf-8"), destra.encode("utf-8")))
    if not regole:
        raise Fermo("file delle sostituzioni vuoto")
    return regole


def applica(regole, dati):
    # git-filter-repo salta i blob che hanno un byte nullo nei primi 8 KiB: la verifica fa lo stesso.
    if b"\0" in dati[:8192]:
        return dati
    for tipo, sinistra, destra in regole:
        dati = sinistra.sub(destra, dati) if tipo == "regex" else dati.replace(sinistra, destra)
    return dati


def conta_residui(cartella, regole):
    """Occorrenze del lato sinistro in tutti i diff e i messaggi raggiungibili da un riferimento."""
    cmd = ["git", "-C", str(cartella), "log", "--all", "-p", "--no-color", "--no-textconv",
           "--no-ext-diff", "--format=%n%B"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    totale = 0
    for riga in p.stdout:
        for tipo, sinistra, _ in regole:
            totale += len(sinistra.findall(riga)) if tipo == "regex" else riga.count(sinistra)
    p.wait()
    if p.returncode != 0:
        raise Fermo("git log non leggibile in %s" % cartella)
    return totale


def riferimenti(cartella):
    # Solo rami e tag, cioè ciò che si pubblica: git-filter-repo toglie il remoto origin dalla copia
    # riscritta, e in una copia mirror con quel remoto spariscono anche i refs/remotes copiati.
    righe = git(cartella, "for-each-ref", "--format=%(objectname) %(refname)", "refs/heads", "refs/tags").splitlines()
    return {r.split(" ", 1)[1]: r.split(" ", 1)[0] for r in righe if r}


def albero(cartella, rif):
    voci = {}
    for voce in git(cartella, "ls-tree", "-r", "-z", rif).split("\0"):
        if voce:
            meta, nome = voce.split("\t", 1)
            voci[nome] = meta.split()[2]
    return voci


def blob(cartella, oggetto):
    return subprocess.run(["git", "-C", str(cartella), "cat-file", "blob", oggetto], capture_output=True, check=True).stdout


def filter_repo_disponibile():
    p = subprocess.run([sys.executable, "-m", "git_filter_repo", "--version"], capture_output=True)
    return p.returncode == 0


def rimuovi_albero(percorso):
    def sblocca(funzione, voce, _):
        os.chmod(voce, stat.S_IWRITE)
        funzione(voce)
    if Path(percorso).exists():
        shutil.rmtree(percorso, onerror=sblocca)


def scrivi_json(percorso, dati):
    Path(percorso).write_text(json.dumps(dati, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def stato_pulito(repo):
    if git(repo, "status", "--porcelain", "--untracked-files=no"):
        raise Fermo("modifiche tracciate aperte: forse il lavoro di un'altra sessione")
    if git(repo, "stash", "list"):
        raise Fermo("uno stash presente")
    if len(git(repo, "worktree", "list").splitlines()) > 1:
        raise Fermo("più di un albero di lavoro")


def prepara_uno(repo, regole, file_sost, backup, consenti_punta=False):
    repo = Path(repo).resolve()
    if not (repo / ".git").exists():
        raise Fermo("non è un repository git")
    stato_pulito(repo)
    prima = conta_residui(repo, regole)
    if prima == 0:
        return "già pulito, niente da fare"
    remoto = git(repo, "remote", "get-url", "--push", "origin")
    dove = backup / repo.name
    dove.mkdir(parents=True, exist_ok=True)
    mirror, lavoro = dove / "mirror.git", dove / "lavoro.git"
    if (dove / "stato.json").is_file():
        vecchio = json.loads((dove / "stato.json").read_text(encoding="utf-8"))
        if vecchio.get("verificato"):
            raise Fermo("già pubblicato il %s, ma ha di nuovo residui: serve una copia nuova" % vecchio["verificato"])
        if vecchio.get("head_prima") != git(repo, "rev-parse", "HEAD"):
            rimuovi_albero(mirror)
    if not mirror.exists():
        git(repo, "clone", "-q", "--mirror", str(repo), str(mirror))
    rimuovi_albero(lavoro)
    git(dove, "clone", "-q", "--mirror", str(mirror), str(lavoro))
    p = subprocess.run([sys.executable, "-m", "git_filter_repo", "--replace-text", str(file_sost),
                        "--replace-message", str(file_sost), "--prune-empty", "never",
                        "--prune-degenerate", "never", "--force", "--quiet"],
                       cwd=str(lavoro), capture_output=True)
    if p.returncode != 0:
        raise Fermo("git-filter-repo: " + p.stderr.decode("utf-8", "replace").strip()[:300])

    dopo = conta_residui(lavoro, regole)
    if dopo:
        raise Fermo("dopo la riscrittura restano %d occorrenze" % dopo)
    n_prima = git(mirror, "rev-list", "--branches", "--tags", "--count")
    n_dopo = git(lavoro, "rev-list", "--branches", "--tags", "--count")
    if n_prima != n_dopo:
        raise Fermo("commit %s prima e %s dopo" % (n_prima, n_dopo))
    rif_prima, rif_dopo = riferimenti(mirror), riferimenti(lavoro)
    if set(rif_prima) != set(rif_dopo):
        raise Fermo("l'insieme dei riferimenti è cambiato")
    for rif in (r for r in rif_prima if r.startswith("refs/heads/")):
        a, b = albero(mirror, rif_prima[rif]), albero(lavoro, rif_dopo[rif])
        if set(a) != set(b):
            raise Fermo("%s: l'elenco dei file è cambiato" % rif)
        for nome in (n for n in a if a[n] != b[n]):
            if not consenti_punta:
                raise Fermo("%s: la punta cambia in %s, quindi una sostituzione tocca contenuto corrente: "
                            "ancorarla meglio, o dichiararlo con --consenti-punta" % (rif, nome))
            if applica(regole, blob(mirror, a[nome])) != blob(lavoro, b[nome]):
                raise Fermo("%s: %s cambia oltre le sostituzioni" % (rif, nome))

    mappa = lavoro / "filter-repo" / "commit-map"
    shutil.copyfile(mappa, dove / "commit-map")
    (dove / "sostituzioni.percorso").write_text(str(file_sost), encoding="utf-8")
    scrivi_json(dove / "stato.json", {
        "repo": str(repo), "remoto": remoto, "ramo": git(repo, "symbolic-ref", "--short", "HEAD"),
        "head_prima": git(repo, "rev-parse", "HEAD"), "rif_prima": rif_prima, "rif_dopo": rif_dopo,
        "creato": dt.datetime.now().replace(microsecond=0).isoformat(), "residui_prima": prima,
        "commit": int(n_prima), "verificato": None,
    })
    return "pronto: %d occorrenze tolte, %s commit invariati, punte dei rami %s" % (prima, n_prima, "cambiate solo nelle sostituzioni" if consenti_punta else "identiche")


def cmd_prepara(a):
    if not filter_repo_disponibile():
        print("git-filter-repo non installato: pip install --user git-filter-repo")
        return 2
    regole = leggi_sostituzioni(a.sostituzioni)
    backup = Path(a.backup).resolve()
    backup.mkdir(parents=True, exist_ok=True)
    pronti, esito = [], 0
    for repo in a.repo:
        try:
            msg = prepara_uno(repo, regole, Path(a.sostituzioni).resolve(), backup, a.consenti_punta)
            if msg.startswith("pronto"):
                pronti.append(Path(repo).resolve())
        except Fermo as e:
            msg, esito = "saltato: %s" % e, 1
        print("%s: %s" % (Path(repo).name, msg))
    if pronti:
        # Data e ora nel nome: una seconda preparazione nello stesso giorno, su altri repository,
        # sovrascriveva lo script della prima, ancora da lanciare.
        script = backup / ("pubblica-%s.ps1" % dt.datetime.now().strftime("%Y-%m-%d-%H%M%S"))
        strumento = Path(__file__).resolve()
        righe = ["# Generato da sanatura-storia.py prepara: un repository per riga, si ferma al primo errore."]
        for r in pronti:
            righe.append('python "%s" pubblica --repo "%s" --backup "%s" --committa-ancore; if ($LASTEXITCODE -ne 0) { Write-Host "Fermato su %s"; exit 1 }' % (strumento, r, backup, r.name))
        righe.append('python "%s" programma-rimozione --backup "%s" --giorni %d' % (strumento, backup, a.giorni))
        script.write_text("\r\n".join(righe) + "\r\n", encoding="utf-8-sig")
        print("script di pubblicazione: %s" % script)
    return esito


def remoto_teste(remoto):
    teste = {}
    for riga in git(".", "ls-remote", "--heads", "--tags", remoto).splitlines():
        oggetto, rif = riga.split("\t")
        if not rif.endswith("^{}"):
            teste[rif] = oggetto
    return teste


def carica_mappa(mappa_file):
    """Da un hash vecchio, intero o abbreviato, all'hash nuovo della stessa lunghezza."""
    mappa = {}
    for riga in Path(mappa_file).read_text(encoding="utf-8").splitlines()[1:]:
        parti = riga.split()
        if len(parti) == 2:
            mappa[parti[0]] = parti[1]

    def nuovo(vecchio):
        trovati = [k for k in mappa if k.startswith(vecchio)]
        if len(trovati) != 1:
            return None
        return mappa[trovati[0]][:len(vecchio)]
    return nuovo


def rimappa_impronta(repo, nuovo):
    """Il commit dell'impronta di verifica-ripresa, nel file di ripresa privato.

    Senza questo passo la sessione successiva legge un commit registrato che non è più antenato
    di HEAD e lo dichiara come storia riscritta o ramo cambiato. Il file sta in _notes/, ignorato
    da git, quindi non entra nel commit delle ancore."""
    for nome in ("RESUME-PROMPT.md", "RESUME_PROMPT.md"):
        f = Path(repo) / "_notes" / nome
        if not f.is_file():
            continue
        testo = f.read_bytes().decode("utf-8", "surrogateescape")
        i = testo.find("<!-- impronta-ripresa")
        j = testo.find("-->", i) if i >= 0 else -1
        m = re.search(r"commit: ([0-9a-f]{40})", testo[i:j]) if j > i else None
        n = nuovo(m.group(1)) if m else None
        if n and n != m.group(1):
            a = i + m.start(1)
            f.write_bytes((testo[:a] + n + testo[a + 40:]).encode("utf-8", "surrogateescape"))
            return True
    return False


def rimappa_ancore(repo, mappa_file):
    nuovo = carica_mappa(mappa_file)
    candidati = sorted((Path(repo) / ".claude" / "context").glob("*.md"))
    candidati.append(Path(repo) / ".claude" / "memory" / "index.md")
    cambiati, irrisolti = [], []
    for f in (c for c in candidati if c.is_file()):
        righe = f.read_bytes().decode("utf-8").splitlines(keepends=True)
        mod, dentro = False, False
        for i, riga in enumerate(righe):
            corpo = riga.rstrip("\r\n")
            fine = riga[len(corpo):]
            if i == 0 and corpo.strip() == "---":
                dentro = True
                continue
            if dentro and corpo.strip() == "---":
                dentro = False
                continue
            m = RIGA_ANCORA.match(corpo) if dentro else None
            if m:
                n = nuovo(m.group(2))
                if n and n != m.group(2):
                    righe[i], mod = m.group(1) + n + m.group(3) + fine, True
                elif not n:
                    irrisolti.append("%s: %s" % (f.name, m.group(2)))
            elif f.name == "index.md":
                r = RIGA_RIFERIMENTO.search(corpo)
                if r:
                    n = nuovo(r.group(2))
                    if n and n != r.group(2):
                        righe[i], mod = corpo[:r.start(2)] + n + corpo[r.end(2):] + fine, True
        if mod:
            f.write_bytes("".join(righe).encode("utf-8"))
            cambiati.append(f)
    return cambiati, irrisolti


def cmd_ancore(a):
    cambiati, irrisolti = rimappa_ancore(a.repo, a.mappa)
    for f in cambiati:
        print("rimappata: %s" % f)
    for x in irrisolti:
        print("non nella mappa: %s" % x)
    return 0


def cmd_pubblica(a):
    repo = Path(a.repo).resolve()
    dove = Path(a.backup).resolve() / repo.name
    try:
        s = json.loads((dove / "stato.json").read_text(encoding="utf-8"))
    except OSError:
        print("%s: nessuna preparazione in %s" % (repo.name, dove))
        return 2
    lavoro = dove / "lavoro.git"
    try:
        if s.get("verificato"):
            print("%s: già pubblicato il %s" % (repo.name, s["verificato"]))
            return 0
        stato_pulito(repo)
        if git(repo, "rev-parse", "HEAD") != s["head_prima"]:
            raise Fermo("HEAD è cambiato dalla preparazione: rifare prepara")
        remoti = remoto_teste(s["remoto"])
        spinte = []
        for rif, oggetto in remoti.items():
            if rif not in s["rif_prima"]:
                raise Fermo("%s esiste sul remoto ma non in locale" % rif)
            if oggetto == s["rif_dopo"][rif]:
                continue
            if oggetto != s["rif_prima"][rif]:
                raise Fermo("%s sul remoto non coincide con la copia locale: integrare prima" % rif)
            spinte.append("+%s:%s" % (rif, rif))
        if spinte:
            git(lavoro, "push", "-q", s["remoto"], *spinte)
        git(repo, "fetch", "-q", "--no-tags", str(lavoro), "+refs/heads/*:refs/sanatura/*")
        for ramo in git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads").splitlines():
            if not ramo:
                continue
            if ramo == s["ramo"]:
                git(repo, "reset", "-q", "--hard", "refs/sanatura/" + ramo)
            else:
                git(repo, "update-ref", "refs/heads/" + ramo, "refs/sanatura/" + ramo)
        git(repo, "fetch", "-q", "--no-tags", str(lavoro), "+refs/tags/*:refs/tags/*")
        for rif in git(repo, "for-each-ref", "--format=%(refname)", "refs/sanatura").splitlines():
            git(repo, "update-ref", "-d", rif)
        git(repo, "fetch", "-q", "--prune", "origin")
        git(repo, "reflog", "expire", "--expire=now", "--all")
        git(repo, "gc", "-q", "--prune=now")
        regole = leggi_sostituzioni_da_stato(dove)
        if regole is not None and conta_residui(repo, regole):
            raise Fermo("la cartella di lavoro ha ancora residui dopo il riallineamento")
        dopo = remoto_teste(s["remoto"])
        for rif in remoti:
            if dopo.get(rif) != s["rif_dopo"][rif]:
                raise Fermo("%s sul remoto non è la punta riscritta" % rif)
    except Fermo as e:
        print("%s: fermato: %s" % (repo.name, e))
        return 1
    s["verificato"] = dt.datetime.now().replace(microsecond=0).isoformat()
    scrivi_json(dove / "stato.json", s)
    rimuovi_albero(lavoro)
    cambiati, irrisolti = rimappa_ancore(repo, dove / "commit-map")
    impronta = rimappa_impronta(repo, carica_mappa(dove / "commit-map"))
    print("%s: pubblicato e verificato sul remoto, %d ancore rimappate%s" % (
        repo.name, len(cambiati), ", impronta di ripresa rimappata" if impronta else ""))
    for x in irrisolti:
        print("   ancora non nella mappa: %s" % x)
    if cambiati and a.committa_ancore:
        rel = [str(f.relative_to(repo)).replace("\\", "/") for f in cambiati]
        git(repo, "add", "--", *rel)
        git(repo, "commit", "-q", "-m", MESSAGGIO_ANCORE, "--", *rel)
        git(repo, "push", "-q", "origin", s["ramo"])
        print("   commit delle ancore spinto: %s" % git(repo, "rev-parse", "--short", "HEAD"))
    elif cambiati:
        print("   ancore modificate e da committare: %s" % ", ".join(f.name for f in cambiati))
    return 0


def leggi_sostituzioni_da_stato(dove):
    # Il file delle sostituzioni non si copia nel backup: si rilegge dove prepara l'ha preso.
    # Se non è più raggiungibile, il controllo dei residui locali si salta e lo dice.
    origine = dove / "sostituzioni.percorso"
    if origine.is_file():
        p = Path(origine.read_text(encoding="utf-8").strip())
        if p.is_file():
            return leggi_sostituzioni(p)
    print("   file delle sostituzioni non raggiungibile: residui locali non ricontati")
    return None


SCRIPT_RIMOZIONE = r"""# Generato da sanatura-storia.py programma-rimozione. Parte a ogni accesso di Windows.
# Rimuove le copie della sanatura la cui pubblicazione e' verificata e che hanno almeno GIORNI giorni;
# le altre restano. Quando non resta nessuna copia, toglie il proprio avvio automatico.
$radice = 'RADICE'
$giorni = GIORNI
$avvio = 'AVVIO'
$log = Join-Path $radice 'rimozione.log'
$restano = 0
Get-ChildItem -LiteralPath $radice -Directory | ForEach-Object {
  $f = Join-Path $_.FullName 'stato.json'
  if (-not (Test-Path -LiteralPath $f)) { return }
  $s = Get-Content -LiteralPath $f -Raw -Encoding UTF8 | ConvertFrom-Json
  if (-not $s.verificato) { $restano++; Add-Content -LiteralPath $log "$(Get-Date -Format s) $($_.Name): pubblicazione non verificata, resta"; return }
  if (((Get-Date) - [datetime]::Parse($s.creato)).TotalDays -lt $giorni) { $restano++; return }
  Remove-Item -LiteralPath $_.FullName -Recurse -Force -ErrorAction SilentlyContinue
  if (Test-Path -LiteralPath $_.FullName) { $restano++; Add-Content -LiteralPath $log "$(Get-Date -Format s) $($_.Name): rimozione non riuscita" }
  else { Add-Content -LiteralPath $log "$(Get-Date -Format s) $($_.Name): rimosso" }
}
if ($restano -eq 0) { Remove-Item -LiteralPath $avvio -Force -ErrorAction SilentlyContinue; Add-Content -LiteralPath $log "$(Get-Date -Format s) nessuna copia rimasta: avvio automatico tolto" }
"""


def cmd_programma(a):
    backup = Path(a.backup).resolve()
    if os.name != "nt":
        print("Su questo sistema la rimozione si programma a mano, per esempio con una riga @reboot di crontab.")
        return 2
    cartella_avvio = Path(os.environ["APPDATA"]) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"
    avvio = cartella_avvio / "rimozione-backup-storia.cmd"
    script = backup / "rimozione-programmata.ps1"
    testo = SCRIPT_RIMOZIONE.replace("RADICE", str(backup)).replace("GIORNI", str(a.giorni)).replace("AVVIO", str(avvio))
    script.write_text(testo.replace("\n", "\r\n"), encoding="utf-8-sig")
    avvio.write_text('@powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%s"\r\n' % script, encoding="ascii")
    print("rimozione programmata: %s, al primo accesso dopo %d giorni dalla preparazione di ciascuna copia" % (avvio, a.giorni))
    return 0


def autotest():
    if not filter_repo_disponibile():
        print("autotest: git-filter-repo non installato, prova non eseguita")
        return 1
    base = Path(tempfile.mkdtemp(prefix="sanatura-"))
    try:
        remoto, repo, backup = base / "remoto.git", base / "repo", base / "backup"
        git(base, "init", "-q", "--bare", str(remoto))
        git(base, "init", "-q", "-b", "main", str(repo))
        git(repo, "config", "user.name", "Prova")
        git(repo, "config", "user.email", "prova@example.invalid")
        (repo / "a.txt").write_text("progetto: segreto-uno\nlegittimo: segreto\n", encoding="utf-8")
        git(repo, "add", "a.txt")
        git(repo, "commit", "-q", "-m", "primo con segreto-uno")
        primo = git(repo, "rev-parse", "HEAD")
        ctx = repo / ".claude" / "context"
        ctx.mkdir(parents=True)
        (ctx / "S.md").write_bytes(("---\r\nlast-verified-commit: %s\r\n---\r\ntesto\r\n" % primo[:7]).encode())
        (repo / "a.txt").write_text("progetto: anonimo\nlegittimo: segreto\n", encoding="utf-8")
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", "secondo")
        (repo / "_notes").mkdir()
        (repo / ".gitignore").write_text("_notes/\n", encoding="utf-8")
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-q", "-m", "ignora note")
        testa = git(repo, "rev-parse", "HEAD")
        (repo / "_notes" / "RESUME-PROMPT.md").write_text("x\n<!-- impronta-ripresa\ncommit: %s\n-->\n" % testa, encoding="utf-8")
        git(repo, "remote", "add", "origin", str(remoto))
        git(repo, "push", "-q", "origin", "main")
        sost = base / "sost.txt"
        sost.write_text("progetto: segreto-uno==>progetto: anonimo\nsegreto-uno==>anonimo\n", encoding="utf-8")
        regole = leggi_sostituzioni(sost)
        assert conta_residui(repo, regole) == 5, conta_residui(repo, regole)
        ns = argparse.Namespace(repo=[str(repo)], sostituzioni=str(sost), backup=str(backup), giorni=30, consenti_punta=False)
        assert cmd_prepara(ns) == 0
        assert cmd_pubblica(argparse.Namespace(repo=str(repo), backup=str(backup), committa_ancore=True)) == 0
        assert conta_residui(repo, regole) == 0
        assert conta_residui(remoto, regole) == 0
        assert (repo / "a.txt").read_text(encoding="utf-8") == "progetto: anonimo\nlegittimo: segreto\n"
        nuovo_primo = git(repo, "rev-list", "--max-parents=0", "HEAD")
        testo = (ctx / "S.md").read_bytes()
        assert ("last-verified-commit: %s\r\n" % nuovo_primo[:7]).encode() in testo, testo
        assert git(repo, "log", "-1", "--format=%s") == MESSAGGIO_ANCORE
        ripresa = (repo / "_notes" / "RESUME-PROMPT.md").read_text(encoding="utf-8")
        assert ("commit: %s" % git(repo, "rev-parse", "HEAD~1")) in ripresa, ripresa
        assert git(remoto, "rev-parse", "main") == git(repo, "rev-parse", "HEAD")
        assert json.loads((backup / "repo" / "stato.json").read_text(encoding="utf-8"))["verificato"]
        assert prepara_uno(repo, regole, sost, backup) == "già pulito, niente da fare"
        assert cmd_pubblica(argparse.Namespace(repo=str(repo), backup=str(backup), committa_ancore=True)) == 0
        largo = base / "largo.txt"
        largo.write_text("segreto==>x\n", encoding="utf-8")
        try:
            prepara_uno(repo, leggi_sostituzioni(largo), largo, base / "b2")
            raise AssertionError("una sostituzione non ancorata doveva fermare la verifica della punta")
        except Fermo as e:
            assert "la punta cambia" in str(e), e
    except (AssertionError, Fermo) as e:
        print("autotest fallito: %r" % (e,))
        return 1
    finally:
        rimuovi_albero(base)
    print("autotest: riscrittura, verifica, pubblicazione, ancore e ripetizione corrette")
    return 0


def main():
    if "--autotest" in sys.argv[1:]:
        return autotest()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepara")
    p.add_argument("--repo", action="append", required=True)
    p.add_argument("--sostituzioni", required=True)
    p.add_argument("--backup", required=True)
    p.add_argument("--giorni", type=int, default=30)
    p.add_argument("--consenti-punta", action="store_true")
    p = sub.add_parser("pubblica")
    p.add_argument("--repo", required=True)
    p.add_argument("--backup", required=True)
    p.add_argument("--committa-ancore", action="store_true")
    p = sub.add_parser("ancore")
    p.add_argument("--repo", required=True)
    p.add_argument("--mappa", required=True)
    p = sub.add_parser("programma-rimozione")
    p.add_argument("--backup", required=True)
    p.add_argument("--giorni", type=int, default=30)
    a = ap.parse_args()
    try:
        return {"prepara": cmd_prepara, "pubblica": cmd_pubblica, "ancore": cmd_ancore,
                "programma-rimozione": cmd_programma}[a.cmd](a)
    except Fermo as e:
        print("fermato: %s" % e)
        return 2


if __name__ == "__main__":
    sys.exit(main())
