#!/usr/bin/env python3
"""Installa sull'account della sessione i plugin che il progetto dichiara, per Claude Code e per Codex.

Perché esiste. Dal 2026-12-22 il progetto dichiara i plugin del filone qualità del codice
(.claude/settings.json per Claude Code, .codex/config.toml per Codex), ma l'installazione resta
dell'account: aperto su un'altra macchina, con un altro abbonamento o un altro account, il progetto
diceva quali plugin servivano e nessuno li installava. Decisione del proprietario: ciò che il
progetto eredita dal template deve funzionare dentro il progetto, ovunque lo si apra.

Come funziona. Gira come hook SessionStart di progetto (startup e resume). Confronta i plugin
dichiarati attivi con quelli installati sull'account corrente: in Claude Code il registro
installed_plugins.json di CLAUDE_CONFIG_DIR, in Codex la cache plugins/ di CODEX_HOME. Se ne manca
qualcuno avvia l'installazione in un processo staccato, così l'apertura non aspetta la rete:
`claude plugin install <plugin> --marketplace <repo> -y` per ciascuno, oppure
`codex plugin marketplace upgrade` nella cartella del progetto, che installa ciò che
.codex/config.toml abilita. Scrive l'esito in un registro nella cartella temporanea e dice
all'agente che cosa ha avviato. Non riprova più di una volta al giorno per account e progetto.

Non installa niente che il progetto non dichiari, non tocca file del progetto e non fallisce mai:
un hook che si rompe non deve fermare la sessione.

    python installa-plugin.py --hook          (hook SessionStart, JSON dell'evento su stdin)
    python installa-plugin.py --stato         (dice che cosa manca, senza installare)
    python installa-plugin.py --autotest
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def client() -> str:
    return "codex" if os.environ.get("CODEX_PONTE") == "1" else "claude"


def dichiarati(radice: Path):
    """(plugin attivi, marketplace -> repo) dal settings.json del progetto, che è la fonte unica:
    il blocco di .codex/config.toml è generato dallo stesso elenco."""
    try:
        dati = json.loads((radice / ".claude/settings.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return [], {}
    voluti = [k for k, v in (dati.get("enabledPlugins") or {}).items() if v is True and "@" in k]
    repo = {}
    for nome, voce in (dati.get("extraKnownMarketplaces") or {}).items():
        sorgente = (voce or {}).get("source") or {}
        if sorgente.get("repo"):
            repo[nome] = sorgente["repo"]
    return voluti, repo


def installati(cl: str, env=os.environ) -> set[str] | None:
    """Plugin installati sull'account corrente; None se non si sa dove guardare."""
    if cl == "codex":
        casa = Path(env.get("CODEX_HOME") or Path.home() / ".codex")
        cache = casa / "plugins/cache"
        if not cache.is_dir():
            return set()
        return {f"{p.name}@{m.name}" for m in cache.iterdir() if m.is_dir() for p in m.iterdir() if p.is_dir()}
    casa = Path(env.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    try:
        dati = json.loads((casa / "plugins/installed_plugins.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return set((dati.get("plugins") or {}).keys())


def mancanti(radice: Path, cl: str, env=os.environ):
    voluti, repo = dichiarati(radice)
    presenti = installati(cl, env) or set()
    return [p for p in voluti if p not in presenti], repo


def comandi(cl: str, manca: list[str], repo: dict[str, str]) -> list[list[str]]:
    if cl == "codex":
        exe = shutil.which("codex")
        return [[exe, "plugin", "marketplace", "upgrade"]] if exe else []
    exe = shutil.which("claude")
    if not exe:
        return []
    out = []
    for p in manca:
        nome, mercato = p.split("@", 1)
        cmd = [exe, "plugin", "install", p, "-y"]
        if mercato in repo:
            cmd = [exe, "plugin", "install", nome, "--marketplace", repo[mercato], "-y"]
        out.append(cmd)
    return out


def timbro(radice: Path, cl: str, env=os.environ) -> Path:
    conto = env.get("CODEX_HOME") if cl == "codex" else env.get("CLAUDE_CONFIG_DIR")
    chiave = hashlib.sha256(f"{cl}|{conto or 'predefinito'}|{radice.resolve()}".encode("utf-8")).hexdigest()[:16]
    return Path(tempfile.gettempdir()) / f"installa-plugin-{chiave}.json"


def avvia(radice: Path, cmds: list[list[str]], registro: Path) -> None:
    """Lancia i comandi in sequenza in un processo staccato, con l'uscita nel registro."""
    script = ("import subprocess,sys,json\n"
              "cmds=json.loads(sys.argv[1]);out=open(sys.argv[2],'a',encoding='utf-8')\n"
              "for c in cmds:\n"
              "    out.write('$ '+' '.join(c)+'\\n');out.flush()\n"
              "    try:\n"
              "        r=subprocess.run(c,cwd=sys.argv[3],stdout=out,stderr=out,stdin=subprocess.DEVNULL,timeout=900)\n"
              "        out.write('uscita %d\\n'%r.returncode)\n"
              "    except Exception as e:\n"
              "        out.write('errore %s\\n'%e)\n"
              "    out.flush()\n")
    opzioni = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "cwd": str(radice)}
    if os.name == "nt":
        opzioni["creationflags"] = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    else:
        opzioni["start_new_session"] = True
    subprocess.Popen([sys.executable, "-c", script, json.dumps(cmds), str(registro), str(radice)], **opzioni)


def esegui(radice: Path, installa: bool, env=os.environ, oggi: str | None = None) -> str:
    cl = client() if env is os.environ else ("codex" if env.get("CODEX_PONTE") == "1" else "claude")
    manca, repo = mancanti(radice, cl, env)
    if not manca:
        return ""
    oggi = oggi or dt.date.today().isoformat()
    t = timbro(radice, cl, env)
    registro = t.with_suffix(".log")
    gia = {}
    try:
        gia = json.loads(t.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    nomi = ", ".join(manca)
    if cl == "codex":
        dopo = "a installazione finita apri una sessione nuova di Codex; gli hook dei plugin si approvano con /hooks"
        a_mano = "codex plugin marketplace upgrade, dalla cartella del progetto"
    else:
        dopo = "a installazione finita lancia /reload-plugins"
        a_mano = "/plugin install <nome> per ciascuno, poi /reload-plugins"
    if not installa:
        return f"Plugin del progetto non installati su questo account ({cl}): {nomi}."
    if gia.get("giorno") == oggi and gia.get("mancanti") == manca:
        return (f"Plugin del progetto non installati su questo account ({cl}): {nomi}. L'installazione automatica è già "
                f"stata tentata oggi e non è riuscita: registro {registro}. A mano: {a_mano}. "
                "ISTRUZIONE PER L'AGENTE: dillo all'utente nella prima risposta, con il registro.")
    cmds = comandi(cl, manca, repo)
    if not cmds:
        return (f"Plugin del progetto non installati su questo account ({cl}): {nomi}, e il comando `{cl}` non è nel "
                f"PATH per installarli da qui. A mano: {a_mano}. ISTRUZIONE PER L'AGENTE: dillo all'utente nella prima risposta.")
    try:
        t.write_text(json.dumps({"giorno": oggi, "mancanti": manca}), encoding="utf-8")
        avvia(radice, cmds, registro)
    except OSError as e:
        return f"Plugin del progetto non installati ({cl}): {nomi}; installazione non avviata ({e}). A mano: {a_mano}."
    return (f"Plugin del progetto non installati su questo account ({cl}): {nomi}. Installazione avviata in background, "
            f"registro {registro}; {dopo}. ISTRUZIONE PER L'AGENTE: dillo all'utente nella prima risposta.")


def autotest() -> int:
    import contextlib
    casi = []
    with tempfile.TemporaryDirectory() as d:
        r = Path(d) / "prj"
        (r / ".claude").mkdir(parents=True)
        (r / ".claude/settings.json").write_text(json.dumps({
            "enabledPlugins": {"a@m1": True, "b@m2": True, "spento@m1": False},
            "extraKnownMarketplaces": {"m2": {"source": {"source": "github", "repo": "o/r"}}}}), encoding="utf-8")
        casa = Path(d) / "account"
        (casa / "plugins").mkdir(parents=True)
        (casa / "plugins/installed_plugins.json").write_text(json.dumps({"plugins": {"a@m1": []}}), encoding="utf-8")
        env = {"CLAUDE_CONFIG_DIR": str(casa)}
        m, repo = mancanti(r, "claude", env)
        casi.append(("manca solo il plugin attivo non installato", m == ["b@m2"]))
        casi.append(("il plugin spento dal progetto non si installa", "spento@m1" not in m))
        with contextlib.suppress(Exception):
            cmd = comandi("claude", m, repo)
            if cmd:
                casi.append(("il marketplace dichiarato passa come sorgente", "--marketplace" in cmd[0] and "o/r" in cmd[0]))
        casi.append(("senza installare dice che cosa manca", "b@m2" in esegui(r, False, env)))
        cx = Path(d) / "codex"
        (cx / "plugins/cache/m1/a").mkdir(parents=True)
        (cx / "plugins/cache/m2/b").mkdir(parents=True)
        casi.append(("in Codex la cache completa non chiede niente",
                     esegui(r, True, {"CODEX_PONTE": "1", "CODEX_HOME": str(cx)}) == ""))
        (casa / "plugins/installed_plugins.json").write_text(json.dumps({"plugins": {"a@m1": [], "b@m2": []}}), encoding="utf-8")
        casi.append(("tutto installato: nessun messaggio e nessuna azione", esegui(r, True, env) == ""))
        vuoto = Path(d) / "senza"
        vuoto.mkdir()
        casi.append(("un progetto senza dichiarazioni non fa niente", esegui(vuoto, True, env) == ""))
    ok = sum(1 for _, v in casi if v)
    for nome, v in casi:
        print(("ok   " if v else "KO   ") + nome)
    print(f"{ok} casi superati su {len(casi)}")
    return 0 if ok == len(casi) else 1


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--autotest" in argv:
        return autotest()
    radice = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    try:
        if "--hook" in argv:
            try:
                evento = json.loads(sys.stdin.read() or "{}")
            except ValueError:
                evento = {}
            if evento.get("cwd") and not os.environ.get("CLAUDE_PROJECT_DIR"):
                radice = Path(evento["cwd"])
            if str(evento.get("source") or "startup") not in ("startup", "resume"):
                return 0
            testo = esegui(radice, True)
        else:
            testo = esegui(radice, False) or "Tutti i plugin dichiarati dal progetto sono installati su questo account."
        if testo:
            print(testo)
    except Exception as e:  # noqa: BLE001 - l'hook non deve mai fermare la sessione
        print(f"installa-plugin: controllo non eseguito ({e})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
