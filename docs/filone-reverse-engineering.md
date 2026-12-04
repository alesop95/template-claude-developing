# Filone: reverse engineering, cioè capire un software di cui non si ha il sorgente

> Aperto il 2026-12-04 su mandato del proprietario, da un progetto istanziato. Settore di destinazione: Comprensione di una codebase, dove già vive il pacchetto `rea`. Stato: il pacchetto è voce di catalogo e combina due motori; le altre vie restano osservazioni con le condizioni d'ingresso.

## Il mandato

Tutto ciò che il template porta è gratuito o open source, per decisione del proprietario del 2026-12-04: uno strumento che chiede una licenza a pagamento non entra, nemmeno come opzione. Il proprietario vuole che il pacchetto `rea` sia completo come gli altri filoni e il più forte disponibile. Non vuole un singolo strumento preso così com'è: vuole la combinazione delle parti migliori di ciascuno. Due fonti o due strumenti non si rendono mai esclusivi. Chiede anche che i motori siano attivi in ogni progetto che ne ha bisogno, attraverso l'allineamento dal template e la ripresa con `riprendi`, senza passare dalla configurazione dell'account.

## Che cosa c'è, letto il 2026-12-04

Sulla macchina del progetto d'origine sono stati letti due motori, con il loro aiuto e la loro diagnostica.

Craft Anything 0.6.1 dell'organizzazione `storytold`, la stessa della suite ArtCraft. È scritto in Rust, con licenza MIT o Apache-2.0: le schede dei terzi non concordano, e il file della licenza va riletto nel repository. Ha la riga di comando `craft-anything-cli` e un server MCP, `craft-anything-cli mcp`, con una modalità ristretta. Studia siti, applicazioni desktop e mobili, giochi e file. Fa ricostruire una funzione da un agente in un progetto nuovo e la confronta con l'originale. Parte in modalità clean-room. Trova da sé i motori facoltativi e con `doctor` dice quali mancano. Le recensioni lo descrivono come alfa iniziale ([andrew.ooo](https://andrew.ooo/posts/craft-anything-review-rust-reverse-engineering-ai-rebuild/), [starlog](https://starlog.is/articles/developer-tools/storytold-craft-anything)).

REA 7.0.0 di morluto, licenza MIT, distribuito su npm come `rea-agents`. Senza motori aggiuntivi fa analisi statica di JavaScript, Electron, .NET e metadati Go. Su Windows usa Ghidra in sola lettura. Il suo installatore guidato scrive nella configurazione dell'account: lo dichiara il piano di `--dry-run`.

Fuori, da una ricerca del 2026-12-04 su elenchi di terzi, i cui numeri non sono verificati sui repository:
- Per Ghidra ci sono sei server MCP principali, in due famiglie: estensione dentro l'interfaccia, con modo headless, oppure headless con PyGhidra. Fra questi ReVa, `bethington/ghidra-mcp` e `pyghidra-mcp` ([confronto di devirt](https://buttondown.com/devirt/archive/ghidra-mcp/), [pyghidra-mcp](https://docsearch.algolia.com/mcp/docs/repo/clearbluejar/pyghidra-mcp)).
- I server per IDA Pro (`ida-pro-mcp`) e per Binary Ninja sono open source, ma i programmi che pilotano sono a pagamento: restano fuori dal template ([scheda](https://enterprisedna.co/directories/mcp/mrexodia-ida-pro-mcp)).
- Per Android, JADX-MCP-SERVER con il plugin JADX-AI.
- Server multi-strumento: Revula, che usa soltanto strumenti liberi (Frida, Ghidra headless, GDB/LLDB, radare2, rizin, apktool, jadx). re-mcp espone insieme IDA Pro e Ghidra, e se ne potrebbe usare solo la parte Ghidra ([mcp.so](https://mcp.so/tags/reverse-engineering), [re-mcp](https://glama.ai/mcp/servers/jtsylve/re-mcp)).

## La decisione

Il pacchetto `rea` combina i motori invece di sceglierne uno. La combinazione sta in tre pezzi. La skill `rea-indagine` ha una tabella di terreni: per ogni tipo di bersaglio dice quale motore usare per primo e quale per la seconda lettura. Ha anche una regola: una conclusione su cui si appoggia una decisione si conferma con il secondo motore, e una divergenza resta una domanda aperta. Lo strumento `rea-motori.py` registra nel `.mcp.json` del progetto tutti i motori che la macchina offre e li accende insieme; è idempotente e non scrive mai nell'account. La prima cosa che la skill fa è lanciarlo, quindi un progetto che ha adottato il pacchetto ha i motori accesi appena serve un'indagine. L'allineamento porta la skill e lo strumento a ogni progetto che ha adottato `rea`, prendendoli dal ramo principale del template.

## Le condizioni per allargare

Un server per Ghidra entra quando un bersaglio nativo lo richiede davvero e Ghidra è installato: si sceglie fra la famiglia con l'estensione e quella headless dopo averne letto il repository e la licenza, e lo strumento lo registra come terzo motore. I motori a pagamento (IDA Pro, Binary Ninja, Hopper, JEB) non entrano: dove servirebbero, l'alternativa libera è Ghidra, oppure radare2 e rizin attraverso Revula. Revula interessa per la parte che gira, cioè Frida e il debugger, che su Windows nativo REA non offre; va provato in una macchina virtuale, perché nessuno di questi strumenti è una sandbox.

## Che cosa resta da verificare

Nessuno dei due motori è stato ancora provato su un bersaglio reale: questa scheda viene dall'aiuto dei programmi e da fonti lette, non da un'indagine. Il primo uso reale è previsto in un progetto istanziato sulle memorie di traduzione, e il suo documento di indagine dirà quali righe della tabella reggono.
