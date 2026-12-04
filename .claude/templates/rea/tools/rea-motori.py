#!/usr/bin/env python3
"""Motori di reverse engineering del pacchetto rea: rileva, registra nel progetto, accende.

Il pacchetto non sceglie un motore contro l'altro: registra tutti quelli disponibili sulla
macchina e li accende insieme, perche' la skill rea-indagine li usa per tipo di bersaglio e
conferma le conclusioni importanti con un secondo motore. La registrazione sta nel .mcp.json
del progetto e la scelta di accensione in .claude/settings.local.json, mai nella
configurazione dell'account: un server di account partirebbe in ogni progetto.

    python tools/rea-motori.py controlla      # che cosa c'e' sulla macchina e nel progetto
    python tools/rea-motori.py applica        # registra e accende, idempotente
    python tools/rea-motori.py --autotest

Esce con 0 se il progetto e' allineato a cio' che la macchina offre, 1 se applica
cambierebbe qualcosa, 2 per un errore di ingresso. Solo libreria standard.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REA_VERSIONE = "7.0.0"
NODE_MINIMI = {22: (22, 23, 4), 24: (24, 22, 1), 26: (26, 12, 1)}

CANDIDATI_CRAFT = [
    os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "Craft Anything", "craft-anything-cli.exe"),
    os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Craft Anything", "craft-anything-cli.exe"),
    "/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli",
]


class ErroreIngresso(Exception):
    pass


def trova_craft():
    p = shutil.which("craft-anything-cli")
    if p:
        return p
    for c in CANDIDATI_CRAFT:
        if c and os.path.isfile(c):
            return c
    return None


def versione_node():
    if not shutil.which("node"):
        return None
    try:
        out = subprocess.run(["node", "-v"], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.match(r"v(\d+)\.(\d+)\.(\d+)", out.strip())
    return tuple(int(x) for x in m.groups()) if m else None


def node_adatto(v):
    if v is None:
        return False
    if v[0] in NODE_MINIMI:
        return v >= NODE_MINIMI[v[0]]
    return v[0] > 26


def motori(craft, node):
    """Server che la macchina puo' offrire, nell'ordine in cui la skill li prova."""
    m = {}
    if craft:
        m["craft-anything"] = {"command": craft.replace("\\", "/"), "args": ["mcp"]}
    if node_adatto(node):
        if os.name == "nt":
            m["rea"] = {"command": "cmd", "args": ["/c", "npx", "-y", "--package", f"rea-agents@{REA_VERSIONE}", "rea", "mcp"]}
        else:
            m["rea"] = {"command": "npx", "args": ["-y", "--package", f"rea-agents@{REA_VERSIONE}", "rea", "mcp"]}
    return m


def leggi_json(p, vuoto):
    if not p.exists():
        return vuoto
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise ErroreIngresso(f"{p}: JSON non valido ({e}); non lo tocco")


def scrivi_json(p, dati):
    testo = json.dumps(dati, ensure_ascii=False, indent=2) + "\n"
    if p.exists() and p.read_text(encoding="utf-8-sig") == testo:
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(p.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(testo)
        os.replace(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    return True


def piano(radice, offerti):
    """Restituisce (mcp, impostazioni, cambi) senza scrivere."""
    mcp = leggi_json(radice / ".mcp.json", {"mcpServers": {}})
    imp = leggi_json(radice / ".claude" / "settings.local.json", {})
    serv = mcp.setdefault("mcpServers", {})
    cambi = []
    for nome, voce in offerti.items():
        if serv.get(nome) != voce:
            cambi.append(f"registra {nome}")
            serv[nome] = voce
    accesi = list(imp.get("enabledMcpjsonServers", []))
    spenti = list(imp.get("disabledMcpjsonServers", []))
    for nome in offerti:
        if nome in spenti:
            spenti.remove(nome)
            cambi.append(f"togli {nome} dagli spenti")
        if nome not in accesi:
            accesi.append(nome)
            cambi.append(f"accendi {nome}")
    if offerti:
        imp["enabledMcpjsonServers"] = accesi
        if "disabledMcpjsonServers" in imp or spenti:
            imp["disabledMcpjsonServers"] = spenti
    return mcp, imp, cambi


def esegui(radice, applica, craft=None, node=None, rileva=True):
    if rileva:
        craft, node = trova_craft(), versione_node()
    offerti = motori(craft, node)
    righe = [f"Craft Anything: {craft or 'non trovato'}",
             f"Node per REA: {'.'.join(map(str, node)) if node else 'assente'}{'' if node_adatto(node) else ' (non adatto: REA non si registra)'}"]
    if not offerti:
        righe.append("Nessun motore disponibile: installare Craft Anything dalla suite ArtCraft o Node adatto per REA.")
        return 1, righe
    mcp, imp, cambi = piano(radice, offerti)
    if not cambi:
        righe.append(f"Allineato: {', '.join(offerti)} registrati e accesi nel progetto.")
        return 0, righe
    if not applica:
        righe += [f"Da fare: {c}" for c in cambi] + ["Lanciare con applica."]
        return 1, righe
    scrivi_json(radice / ".mcp.json", mcp)
    scrivi_json(radice / ".claude" / "settings.local.json", imp)
    righe += [f"Fatto: {c}" for c in cambi] + ["Valgono dalla prossima sessione del client."]
    return 0, righe


def autotest():
    esiti = []

    def ok(nome, cond):
        esiti.append((nome, bool(cond)))

    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        (r / ".claude").mkdir()
        (r / ".mcp.json").write_text(json.dumps({"mcpServers": {"altro": {"command": "x"}}}), encoding="utf-8")
        (r / ".claude" / "settings.local.json").write_text(json.dumps({"enabledMcpjsonServers": ["altro"], "disabledMcpjsonServers": ["rea"], "permissions": {"allow": ["Bash(ls)"]}}), encoding="utf-8")
        c, _ = esegui(r, False, "/opt/craft-anything-cli", (22, 23, 5), rileva=False)
        ok("controlla segnala lavoro da fare", c == 1)
        ok("controlla non scrive", "craft" not in (r / ".mcp.json").read_text(encoding="utf-8"))
        c, _ = esegui(r, True, "/opt/craft-anything-cli", (22, 23, 5), rileva=False)
        m = json.loads((r / ".mcp.json").read_text(encoding="utf-8"))
        s = json.loads((r / ".claude" / "settings.local.json").read_text(encoding="utf-8"))
        ok("applica registra i due motori", {"craft-anything", "rea"} <= set(m["mcpServers"]))
        ok("applica conserva gli altri server", "altro" in m["mcpServers"])
        ok("applica accende entrambi", {"craft-anything", "rea", "altro"} <= set(s["enabledMcpjsonServers"]))
        ok("applica toglie rea dagli spenti", "rea" not in s["disabledMcpjsonServers"])
        ok("applica conserva i permessi", s["permissions"]["allow"] == ["Bash(ls)"])
        prima = (r / ".mcp.json").read_bytes() + (r / ".claude" / "settings.local.json").read_bytes()
        c, _ = esegui(r, True, "/opt/craft-anything-cli", (22, 23, 5), rileva=False)
        dopo = (r / ".mcp.json").read_bytes() + (r / ".claude" / "settings.local.json").read_bytes()
        ok("seconda applica non cambia niente", c == 0 and prima == dopo)
        ok("Node vecchio esclude REA", "rea" not in motori("/x", (22, 19, 0)))
        ok("Node 23 escluso", "rea" not in motori(None, (23, 5, 0)))
        ok("senza motori esce con 1", esegui(r, True, None, None, rileva=False)[0] == 1)
        (r / ".mcp.json").write_text("{rotto", encoding="utf-8")
        try:
            esegui(r, True, "/opt/x", (22, 23, 5), rileva=False)
            ok("JSON rotto ferma senza scrivere", False)
        except ErroreIngresso:
            ok("JSON rotto ferma senza scrivere", (r / ".mcp.json").read_text(encoding="utf-8") == "{rotto")
    for nome, esito in esiti:
        if not esito:
            print(f"FALLITO: {nome}")
    n = sum(e for _, e in esiti)
    print(f"autotest: {n}/{len(esiti)} superati")
    return 0 if n == len(esiti) else 1


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    if "--autotest" in argv:
        return autotest()
    if not argv or argv[0] not in ("controlla", "applica"):
        print(__doc__)
        return 2
    radice = Path(argv[1]) if len(argv) > 1 else Path.cwd()
    try:
        codice, righe = esegui(radice, argv[0] == "applica")
    except ErroreIngresso as e:
        print(f"ERRORE: {e}")
        return 2
    print("\n".join(righe))
    return codice


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
