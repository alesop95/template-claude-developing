# Istruzioni per Codex

All'avvio elenca ricorsivamente i file Markdown sotto `.claude/rules/` e leggi tutte le regole senza una condizione `paths` nel frontmatter, incluse quelle dei pacchetti adottati. Per le regole con `paths`, leggi il frontmatter e applicale quando il lavoro interessa i percorsi dichiarati. I quattro file nominati più sotto non esauriscono le regole attive. Questo inventario riguarda le regole istanziate, non le copie sotto `.claude/templates/`.

Questo repository è il template del sistema di progetto condiviso da Claude Code e Codex. `CLAUDE.md` è la fonte canonica delle istruzioni di questo repository: leggilo per intero prima di operare. Lo standard completo vive in `.claude/PROJECT-SYSTEM.md`.

All'apertura leggi e segui `.claude/skills/riprendi/SKILL.md`, anche quando l'utente non ha scritto un comando slash: esegui prima `python .claude/templates/tools/verifica-ripresa.py`, poi i controlli di apertura prescritti da `CLAUDE.md`. In questo repository gli strumenti condivisi si trovano sotto `.claude/templates/tools/`, non in `tools/`. La procedura resta canonica e non dipende dagli hook del client. In Codex CLI la richiesta esplicita è `$riprendi` o la selezione da `/skills`; il testo «segui la skill riprendi» permette comunque di leggere il file direttamente.

Esegui `python .claude/templates/tools/codex-parita.py --project-root . --check` all'inizio della sessione: controlla wrapper delle skill, hook e agenti Codex insieme. Le skill canoniche vivono in `.claude/skills/`; gli omonimi file sotto `.agents/skills/` sono wrapper generati di discovery per Codex e rimandano alla fonte canonica. Se il controllo segnala drift, rigenerali con lo stesso comando senza `--check` e riesegui la verifica.

Le regole sempre attive per Claude Code valgono identiche per te, anche se non le carichi in automatico: leggi all'inizio `.claude/rules/chat-non-e-memoria.md`, `.claude/rules/interaction-style.md`, `.claude/rules/git-commands-format.md` e `.claude/rules/token-economy.md`. Quest'ultima vale per te quanto per Claude e in più ti riguarda in proprio: dal 2026-10-12 una parte del risparmio del template è attuata da una mod di Claude Code, che è un plugin del suo processo e a te non arriva, quindi la scelta del modello economico per il lavoro meccanico resta un tuo gesto, al lancio della radice o nel profilo, salvo per i subagent di progetto, i cui ruoli in `.codex/agents` portano modello e sforzo quando `.claude/instradamento-modelli.json` ha la sezione `codex.agenti`, e la regola è il posto in cui sta scritta. Dal 2026-11-30 Claude Code e Codex si comportano in modo identico con questo sistema (sezione 25 di `.claude/PROJECT-SYSTEM.md`): gli hook e i divieti di `.claude/settings.json` ti arrivano attraverso `.codex/hooks.json` e `codex-ponte.py`, una volta approvati con `/hooks`; i subagent di `.claude/agents` sono i ruoli di `.codex/agents`; lo scratchpad della sessione te lo dichiara il ponte all'avvio, e lo pulisci con `pulisci-scratchpad.py` come Claude. Questi file si generano con `codex-parita.py` e non si modificano a mano. In pratica: a ogni giro di lavoro sostanziale aggiorni memoria e contesto e dichiari in una riga i file scritti; a fine lavoro aggiorni `_notes/RESUME-PROMPT.md` e scrivi in `_notes/COMMIT-MSG.txt` il messaggio di commit proposto, una riga di al massimo 72 caratteri, e lo stesso fai a ogni milestone a metà sessione proponendo di lanciare `chiudi`; la chiusura la esegue l'utente con `.claude/templates/tools/chiudi-sessione.ps1`. Nessun commit porta attribuzioni a un agente: niente `Co-Authored-By` né firme generate, e l'hook `.githooks/commit-msg` rifiuta i messaggi che le contengono. <!-- ref-assente -->

Le operazioni di `git add`, commit, push e deploy restano manuali dell'utente. Non modificare le variazioni estranee già presenti nel working tree.

<!-- >>> indice delle capacità: generato da codex-parita.py da .claude/capacita.md, non modificare -->

## Indice delle capacità

Prima di costruire a mano si pesca qui; ciò che manca si cerca con `python .claude/templates/tools/cerca-pacchetto.py --progetto . <parole>`.

### Diagrammi, grafi e memoria

| Bisogno | Pacchetto | Comando | Stato |
|---|---|---|---|
| diagramma versionato (.mmd) | `diagrams` | `node .claude/templates/tools/render-diagrams.mjs` | da decidere |
| diagramma modificabile o di rete (.drawio) | `drawio-skill` | skill | da decidere |
| diagramma per una pagina (HTML, SVG) | `diagram-design` | skill | da decidere |
| grafo del codice o dei documenti | `graphify` | `graphify . (CLI)` | da decidere |
| impatto di un oggetto nel codice | `analisi-codice` | skill | presente |
| cercare nella memoria | `vault-di-progetto` | `python .claude/templates/vault-di-progetto/tools/vault-progetto.py trova <parole>` | da decidere |

### Strumenti in tools/ non nominati in CLAUDE.md

`fix-accents`, `fix-dashes`, `fix-missing-accents`

<!-- <<< indice delle capacità -->
