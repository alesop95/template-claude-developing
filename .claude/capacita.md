# Indice delle capacità
<!-- generato da capacita-progetto.py: non modificare, si rigenera con --scrivi -->

Prima di costruire a mano si pesca qui; ciò che manca si cerca con `python .claude/templates/tools/cerca-pacchetto.py --progetto . <parole>`.

## Diagrammi, grafi e memoria

| Bisogno | Pacchetto | Comando | Stato |
|---|---|---|---|
| diagramma versionato (.mmd) | `diagrams` | `node .claude/templates/tools/render-diagrams.mjs` | da decidere |
| diagramma modificabile o di rete (.drawio) | `drawio-skill` | skill | da decidere |
| diagramma per una pagina (HTML, SVG) | `diagram-design` | skill | da decidere |
| grafo del codice o dei documenti | `graphify` | `graphify . (CLI)` | da decidere |
| impatto di un oggetto nel codice | `analisi-codice` | skill | presente |
| cercare nella memoria | `vault-di-progetto` | `python .claude/templates/vault-di-progetto/tools/vault-progetto.py trova <parole>` | da decidere |

## Strumenti in tools/ non nominati in CLAUDE.md

`fix-accents`, `fix-dashes`, `fix-missing-accents`
