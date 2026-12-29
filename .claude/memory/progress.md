
## 2026-12-16 - Strumento di trascrizione comune, dati separati

Chiarimento del proprietario: i progetti aziendali e privati riusano il tool locale di macchina come base, anche tramite adattatori GPU o SSH. Codice eseguibile e pesi pubblici possono essere comuni; originali, trascrizioni, prompt con dati, indici, cache di contenuto, accessi e risultati appartengono al progetto chiamante. Un adattatore collaudato non impone una riscrittura o un blocco del lavoro. Posizione reale del tool nel registro privato di macchina del template, senza dati di progetti.

**File:** riferimento canonico di fonti-non-recuperabili, guida voicestudio e README; registro privato degli strumenti e consegna privata della modifica. Adottata la norma nel progetto chiamante. Le variazioni estranee del template sono conservate; commit, push e distribuzione globale restano manuali.

**Template:** nessuna.


## 2026-12-16 - Compatibilità dei report con gli strumenti locali

Documentata nel pacchetto analisi-codice la conservazione di generatori personalizzati ed export esistenti durante il collegamento di strumenti locali. Sei autotest di generazione/estrazione e un giro del contenuto riusciti nel progetto destinatario, con impronte degli strumenti e del report invariate. Nessuna modifica alla resa o ai generatori. Consegna e prove nel livello privato; nessun commit o allineamento globale automatico.

## 2026-12-18 - Raccolte annidate nel catalogo analisi

Lezione: recepita L-001 del progetto istanziato. Il comando ricerca.py indice usa le raccolte dichiarate in analisi-codice.json e collega le ricerche annidate con lo stesso renderer documentale adottato dal progetto. I fascicoli al primo livello restano nel percorso classico. La generazione confronta i byte prima di sostituire i file e preserva l'indice se il renderer fallisce. La CLI dedicata opera sul solo indice locale.

Parità: riga indice-ricerche-gerarchico, prove del percorso classico, gerarchia, collegamenti, idempotenza e perimetro con entrambi i client. Controllo completo verifica-parita.py --esegui: 23 funzionalità, 87 strumenti, zero problemi. In questa configurazione Windows le prove pytest hanno richiesto una directory basetemp dedicata. Verifica del README pubblico con --check --bundle superata. Nessun commit o distribuzione eseguiti.

## 2026-12-21 - Memoria di sessione: l'aggancio viaggia con il progetto

Il 2026-12-18 la ripresa era passata a `memoria-sessione.py`, agganciato agli account Claude di una sola macchina: un altro abbonamento, un'altra macchina o Codex senza la copia protetta non rileggevano punti fermi e stato e non salvavano lo storico. Il proprietario lo ha fermato, e l'aggancio ora sta nel `.claude/settings.json` del progetto su SessionStart, PostToolUse e Stop, con `hook --livello progetto`. `allinea-dal-template.py` lo fonde in ogni progetto senza toccare gli agganci propri, idempotente, e `codex-parita.py` lo porta in `.codex/hooks.json` attraverso il ponte. L'hook di account resta rete di sicurezza e tace del tutto dove il progetto ha il proprio; `verifica-ripresa.py --dopo-azzeramento` non ripete il testo. Su un clone senza `_notes/` l'apertura dichiara che il livello privato non viaggia con git e chiede di trasferirlo.

Misure: autotest di `memoria-sessione.py` 22/22, `verifica-ripresa.py` 42/42, `test-parita.py memoria-sessione` verde per Claude e per Codex, con l'iniezione dei punti fermi provata attraverso il ponte di Codex in un progetto di prova; la passata due volte non cambia niente (`test_parita_passata`). Nello stesso commit entra il lavoro rimasto non committato dal 16 al 21/12 di altre sessioni, su decisione del proprietario, con le correzioni chieste da `chiudi -SoloControlli`: trattini e accenti, tre documenti generati rigenerati, descrizione in testa a due prove, uscita UTF-8 di `Consumo-Agenti.ps1 -Json`, tre falsi riconoscimenti di fonti npm tolti riformulando la prosa, radice temporanea propria per le prove pytest della matrice di parità (un collegamento `pytest-current` del 16/12 non scrivibile le faceva cadere tutte).

**File:** `memoria-sessione.py`, `verifica-ripresa.py`, `allinea-dal-template.py`, `verifica-parita.py`, `test-parita.py`, `tests/test_parita_passata.py`, `parita-client.json`, `.claude/settings.json`, `.codex/hooks.json`, skill `riprendi`, più i file delle altre sessioni.

**Template:** recepisce la lezione L-028 di un progetto istanziato.

## 2026-12-21 - Allineamento della memoria di sessione: due difetti trovati nei progetti

La passata con `-Applica` sui progetti pronti ha scritto l'aggancio di progetto a memoria-sessione e lo ha portato a Codex, ma ventuno progetti sono finiti in prove fallite: nel progetto `tools/verifica-ripresa.py` sta in `tools/` e `memoria-sessione.py` in `.claude/templates/tools/`, mentre la ricerca guardava solo accanto al file, come nel template. Due prove su 42 fallivano in ciascun progetto, nessuna nel template. Ora la ricerca prova anche `../.claude/templates/tools/`: 42 su 42 nel template e in tre progetti verificati a mano. Secondo difetto, trovato al primo caricamento di un progetto senza commit: `lint-memoria.py` cadeva perché `git log` esce con 128 senza HEAD; ora non confronta niente quando HEAD non c'è.

Terzo, ai controlli di chiusura: `verifica-parita.py` cadeva con UnicodeEncodeError stampando l'uscita di una prova sulla console cp1252, e risultava rossa per la console invece che per la parità; ora stampa con sostituzione dei caratteri mancanti.

**File:** `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/verifica-parita.py`, `.claude/templates/memoria-di-progetto/tools/lint-memoria.py`, `.claude/templates/lezioni-recepite.json`.

**Template:** nessuna.

## 2026-12-22 - Passata generale: tre difetti degli strumenti trovati nei progetti

La passata con la memoria di sessione è arrivata a 36 progetti locali e 2 remoti; restano fuori quelli con una sessione aperta o con lavoro in corso sugli stessi file. Tre difetti trovati strada facendo, corretti qui.

Il primo commit di un progetto con 723 file si fermava su Windows: `chiudi-sessione.ps1` passava i percorsi a `git add` come argomenti, una riga di 40.863 caratteri contro un limite di 32.767. La correzione, scritta da una sessione Codex nel progetto e portata qui, passa i percorsi su stdin delimitati da NUL con `verifica-milestone.py --prepara-stage` e controlla che lo stage coincida col perimetro. Due prove nuove in `tests/test_milestone_scope.py`: 800 percorsi oltre il limite vanno in stage, e uno stage diverso dal perimetro si ferma; il metodo vecchio sullo stesso caso fallisce con l'errore 206 di Windows.

`presidio-segreti.py` fermava il commit dei progetti che lo ricevevano senza avere le eccezioni private, sui cinque esempi del proprio autotest. Ora le cinque impronte sono accettate solo dentro quel file, e l'autotest controlla che coincidano con gli esempi presenti: sullo stesso file in un repository senza eccezioni, prima 5 riscontri e ora zero.

`allinea-tutti.ps1 -Solo` su pochi progetti non formava il consenso delle righe anteriori alla storia del template e dichiarava conflitti falsi. Con -Solo si aggiungono le righe comuni dell'ultima corsa che le aveva calcolate: su un progetto di rete da solo, 5 file tornano SUPERATO invece che CONFLITTO.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/templates/tools/presidio-segreti.py`, `.claude/templates/tools/allinea-tutti.ps1`.

**Template:** recepisce la lezione L-006 di un progetto istanziato; le lezioni sugli altri due difetti stanno nel registro del progetto che li ha osservati.

## 2026-12-22 - Plugin di qualità del codice dichiarati nel progetto, revisione prima di chiudi

Decisione del proprietario: i plugin del filone qualità del codice valgono in ogni progetto e su ogni client, e prima di una milestone il codice si revisiona. Fino a oggi stavano solo nel catalogo, e sui tre account Claude era installato soltanto superpowers: nessun agente li usava.

`plugin-progetto.json` elenca marketplace e plugin: superpowers, code-simplifier, ponytail e andrej-karpathy-skills. Il passo 8c di `allinea-dal-template.py` li fonde nel `.claude/settings.json` del progetto (`extraKnownMarketplaces`, `enabledPlugins`) e scrive per Codex un blocco delimitato in `.codex/config.toml`, che Codex legge per i progetti fidati. Non spegne un plugin che il progetto ha messo a false e non ripete una tabella TOML già definita dal progetto. Provato con Codex 0.172 in una configurazione temporanea: dopo `codex plugin marketplace upgrade` i quattro plugin risultano installati e attivi, compresi i tre nel formato di Claude. `memoria-sessione.py` all'apertura elenca i plugin dichiarati che l'account della sessione non ha installati, con il comando per Claude o per Codex. Il template dichiara gli stessi plugin per sé.

La regola sempre attiva `revisione-del-codice.md` prescrive `/code-review` in Claude Code e `/review` in Codex prima di proporre `chiudi` su codice, la registrazione con `revisione-registro.py` e la revisione retroattiva a lotti del codice scritto prima. Il passo `revisione` del pre-commit avvisa, senza bloccare, per i file di codice in stage che nessuna revisione registrata ha visto.

Prove: `tests/test_plugin_progetto.py` (fusione, rispetto di un plugin spento, convivenza con l'aggancio della memoria, idempotenza, blocco Codex valido e stabile) e l'autotest di `revisione-registro.py`.

**File:** `.claude/templates/plugin-progetto.json`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/memoria-sessione.py`, `.claude/templates/tools/revisione-registro.py`, `.claude/templates/tools/tests/test_plugin_progetto.py`, `.claude/templates/readme-sync/githooks/pre-commit.d/revisione`, `.githooks/pre-commit.d/revisione`, `.claude/rules/revisione-del-codice.md`, `.claude/settings.json`, `.codex/config.toml`, `.claude/templates/PACKAGES.md`, `.claude/templates/parita-client.json`, `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md`.

**Template:** nessuna.

## 2026-12-22 - La guardia dello sporco legge le cartelle nuove file per file

Dopo la passata del commit 524d5a8 due progetti sono rimasti fuori da `chiudi-allineamento` come albero-sporco. Avevano non committata la passata precedente, che aveva creato la cartella di test di analisi-codice; la passata nuova doveva aggiungervi un test, e `git status --porcelain` riporta una cartella non tracciata come `cartella/`, che la guardia confrontava per prefisso con i file da scrivere. Il file nuovo, che non esisteva ancora, risultava quindi lavoro di un'altra sessione. `Sporchi` ora usa `-uall`; l'autotest ha un caso con un repository vero. Rilanciata la passata sui due progetti: entrambi applicati.

Deposita inoltre in questo registro la consegna di revisione retroattiva del codice (`.claude/memory/consegne/`), come negli altri 40 progetti.

**File:** `.claude/templates/tools/allinea-tutti.ps1`, `.claude/memory/consegne/f21f04c6a92f410f8299accbba25c404.json`.

**Template:** L-033 di un progetto istanziato.

## 2026-12-22 - Cassetta delle sessioni e controllo Craft come hook di progetto

Gli hook che iscrivono la sessione nella cassetta comune (`posta-hook.py`, all'apertura e alla chiusura) e il controllo delle applicazioni Craft all'avvio stavano solo nelle cartelle dei tre account di questa macchina: aperto con un altro account, con un altro abbonamento o su un'altra macchina, un progetto non li aveva. `hook-progetto.json` li dichiara, e il passo 8d di `allinea-dal-template.py` li fonde nel `.claude/settings.json` di ogni progetto quando lo strumento chiamato esiste nel progetto o arriva con la stessa passata; un gruppo che chiama già lo stesso strumento con lo stesso verbo si sostituisce, il gruppo della memoria di sessione resta ultimo come lo vuole il passo 8b, gli altri hook del progetto restano. Codex li riceve da `codex-parita.py` attraverso il ponte. Il wipe di fine sessione resta di account, perché pulisce i file dell'account e non del progetto. Gli hook di account restano per ora: `posta-hook.py` è idempotente sul nome del partecipante, quindi la doppia iscrizione non crea doppioni.

In Codex il `.codex/hooks.json` di un progetto acquista l'evento SessionEnd: va riapprovato con `/hooks` alla prima apertura.

Prove: `tests/test_hook_progetto.py` (fusione solo se lo strumento c'è, sostituzione del gruppo vecchio, hook propri conservati, idempotenza) e `tests/test_plugin_progetto.py`, che ha trovato due difetti di idempotenza del passo nuovo prima del commit: lo strumento scritto dalla stessa passata non contava, e l'ordine dei gruppi cambiava fra una passata e l'altra.

**File:** `.claude/templates/hook-progetto.json`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_hook_progetto.py`, `.claude/settings.json`, `.codex/hooks.json`, `.codex/codex-parita.json`.

**Template:** nessuna.

## 2026-12-22 - Il progetto installa da sé i plugin che dichiara

Direttiva del proprietario: ciò che un progetto eredita dal template funziona dentro il progetto, su qualunque macchina, account o abbonamento, Claude o Codex. Dichiarare i plugin nel progetto non bastava: l'installazione restava un gesto sull'account, e un progetto aperto altrove diceva quali plugin servivano senza averli. `installa-plugin.py` gira come hook SessionStart di progetto (dichiarato in `hook-progetto.json`, fuso dal passo 8d): confronta i plugin attivi del `.claude/settings.json` con quelli installati sull'account corrente (registro di `CLAUDE_CONFIG_DIR` in Claude Code, cache di `CODEX_HOME` in Codex) e avvia in un processo staccato `claude plugin install <nome> --marketplace <repo> -y` per ciascuno, oppure `codex plugin marketplace upgrade` nella cartella del progetto. Non riprova più di una volta al giorno per account e progetto, scrive un registro nella cartella temporanea, dice all'agente che cosa ha avviato e non ferma mai la sessione. L'avviso dei plugin mancanti esce ora da qui e non più da `memoria-sessione.py`, per non ripeterlo.

Misurato su questa macchina, account 3: mancavano code-simplifier, ponytail e andrej-karpathy-skills; l'hook li ha installati tutti e tre, uscita 0 per ciascuno. Due osservazioni dal registro: ogni `claude plugin install` lanciato da riga di comando fa scattare gli hook SessionEnd dell'account, compreso il wipe, che conserva le sessioni aperte; ponytail dichiara un hook che legge ogni prompt e può approvare o riscrivere le chiamate agli strumenti, ed è il plugin che il proprietario ha scelto.

Prove: autotest di `installa-plugin.py` (7 casi) e `tests/test_hook_progetto.py`.

**File:** `.claude/templates/tools/installa-plugin.py`, `.claude/templates/hook-progetto.json`, `.claude/templates/tools/memoria-sessione.py`, `.claude/templates/parita-client.json`, `.claude/settings.json`, `.codex/hooks.json`, `.codex/codex-parita.json`.

**Template:** L-034 di un progetto istanziato.

## 2026-12-22 - M1 dell'audit: la passata non si blocca sui conflitti e non lascia indietro il filone qualità

Primo passo del piano dell'audit del 2026-12-22 (`_notes/audit-2026-12-22/piano.md`, privato). Due difetti misurati: `allinea-tutti.ps1` applicava la passata solo ai progetti in stato «da-allineare», quindi un solo file in conflitto lasciava un progetto senza plugin, hook e regole nuove (12 progetti su 45); e il passo 8c rispettava i rifiuti del gate e gli `enabled = false` dei progetti, mentre il proprietario ha deciso che il filone qualità vale ovunque.

Ora un progetto in conflitto riceve tutto ciò che non è in conflitto; i file in conflitto non si scrivono e restano accanto i `.conflitto`; il marcatore di allineamento non si scrive e lo stato finale è «parziale», che resta fra quelli da guardare a mano e che `chiudi-allineamento` committa. Il passo 8c accende i plugin dichiarati anche dove il progetto li aveva spenti, in `.claude/settings.json` e nella tabella del progetto in `.codex/config.toml`, e porta i rifiuti di `.claude/pacchetti.json` ad «adottato» conservando sotto `superato` stato, data e motivo di prima.

Le prove di `tests/test_plugin_progetto.py` hanno trovato, prima del commit, che il passo nuovo usava `re` senza importarlo: in ogni progetto con una tabella propria del plugin la passata sarebbe caduta.

La revisione del codice (`/code-review`, livello medio) ha trovato quattro difetti nella prima stesura, tutti confermati e corretti nello stesso giro. Il `.conflitto` di un file alla radice, come `AGENTS.md.conflitto`, faceva finire il progetto «fuori-perimetro» invece che «parziale», ed è proprio il caso per cui la modifica esiste: ora i `.conflitto` non contano come file estranei. Un «parziale» senza marcatore avrebbe fatto rimettere in stage a `chiudi-allineamento` i file delle corse già committate, compresi quelli toccati nel frattempo da un'altra sessione: ora anche il «parziale» scrive il marcatore, con il numero di conflitti aperti. Il superamento dei rifiuti valeva anche per un rifiuto registrato dopo la decisione, e della voce vecchia conservava tre campi: ora tocca solo i rifiuti anteriori al 2026-12-22, li conserva interi, e un rifiuto successivo resta spento anche in `settings.json` e in `.codex/config.toml`. Infine `passata-in-sospeso.py` contava fra i pendenti solo «da-allineare» e «conflitti», quindi con tutti i progetti «parziale» avrebbe detto «passata già fatta» e il promemoria dei conflitti da risolvere sarebbe sparito: ora li conta e lo dice.

**File:** `.claude/templates/tools/allinea-tutti.ps1`, `.claude/templates/tools/chiudi-allineamento.ps1`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/passata-in-sospeso.py`, `.claude/templates/tools/tests/test_plugin_progetto.py`. Prove: `test_plugin_progetto.py` e `test_hook_progetto.py` 5 su 5, autotest di `allinea-tutti` 28 su 28, di `chiudi-allineamento` 40 su 40.

**Template:** nessuna.

## 2026-12-22 - Filoni nuovi dalla richiesta del proprietario: catalogo e documenti

Il proprietario ha chiesto di portare nel template una serie di skill e strumenti (anti-slop e frontend, SEO e contenuti, strumenti agentici, modelli locali, scrittura accademica, vault e second brain, cancellazione sicura dei dischi), organizzati per filone e attivati per progetto. Quindici agenti hanno verificato ogni voce alla fonte, con un verificatore avverso per filone e una sintesi unica; il piano e il dettaglio per voce stanno nel layer privato. Esito: due righe nuove di catalogo, `web-design-guidelines` come skill di revisione del frontend e `obsidian-skills` per i progetti con vault; due righe riscritte, `claude-seo` alla v3.0.0 con installazione per progetto e senza offerta in Codex, e `context7` con la via a riga di comando preferita al server e i limiti del piano gratuito. Due filoni nuovi, `filone-frontend-non-generico.md` e `filone-scrittura-accademica.md`, e cinque filoni esistenti ampliati con le voci in osservazione. Gli scarti sono motivati nei documenti: grill-me è già in `matt-pocock-skills`, Claude Duet è legato all'account e non al progetto, ThinkUI e Uizze sono servizi senza licenza dichiarata, canvas-design inventa un'estetica contro il design system del progetto. Il criterio del frontend è una fonte di riferimento e una skill di revisione per progetto, non tutte le skill di gusto insieme.

Restano aperte cinque domande al proprietario: come il gate scrive un plugin facoltativo per un solo progetto, che oggi si attiva a mano e da cui dipende la parità di `obsidian-skills` in Codex; se `claude-seo` resta a catalogo senza Codex; quando fare le tre prove dal vero (Codex con un modello locale, agent-browser su chrome-headless-shell, ShredOS in macchina virtuale); la fonte predefinita per le pagine nuove; e se `cerca-pacchetto` debba interrogare anche il registro pubblico delle skill. Pendenza: la sezione «Destinazione nel catalogo» di `filone-llm-locali-senza-gpu.md` è superata e va riscritta.

**File:** `.claude/templates/PACKAGES.md`, `.claude/templates/riferimento-voci.json`, `.claude/templates/fonti-a-monte.json`, `docs/FILONI.md`, sette documenti di filone di cui due nuovi, `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md` e `docs/guida-grafica.html` rigenerati.

**Template:** nessuna.

## 2026-12-22 - M2 dell'audit: gli hook git arrivano in ogni progetto e girano anche col gancio globale

Revisione del codice, segreti, risoluzioni e rifiuto delle attribuzioni nei commit erano dichiarati dalle regole ed eseguiti solo nei progetti che avevano già la cartella `.githooks/pre-commit.d/`, cioè 8 su 45. Il passo 5b di `allinea-dal-template.py` ora porta in ogni progetto `.githooks/pre-commit`, `.githooks/commit-msg` e tutti i passi di `pre-commit.d/`, aggiunge a `.gitattributes` la riga che tiene LF gli hook senza estensione, e su Linux mette il bit di esecuzione agli hook di primo livello. Un progetto con husky non riceve niente e ha solo la segnalazione. Il gancio globale della macchina, che vale per i repository senza `core.hooksPath` locale, dopo il controllo delle identità esegue con `sh` i passi di `pre-commit.d/` del progetto, e un `commit-msg` globale nuovo delega a quello del progetto: senza, con `core.hooksPath` globale il controllo delle attribuzioni non girava mai.

La prova di idempotenza su un progetto nuovo ha trovato un difetto del passo 8d del commit di stamattina: la condizione sulla cartella `.claude` saltava gli hook di sessione alla prima passata, perché la cartella nasce nella passata stessa, e li aggiungeva alla seconda. Tolta la condizione, la seconda passata non cambia niente.

Restano due passi che la sessione non può fare. Il bit di esecuzione dei modelli nell'indice del template si mette con `git update-index --chmod=+x` subito prima di un commit, perché messo prima ferma `chiudi` come stage preesistente: è nella coda dei commit. La copia del gancio in `~/.githooks` della macchina differisce dal modello e non ha ancora `commit-msg`: la riallinea l'installatore di M9, non la passata. Non fatti in questo giro: 2d, la riscrittura di un `core.hooksPath` assoluto in relativo, e 2e, le eccezioni di `verifica-portabilita.py`.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/gancio-globale/hooks/pre-commit`, `.claude/templates/gancio-globale/hooks/commit-msg` (nuovo), `.claude/templates/gancio-globale/README.md`, `.gitattributes`, `.claude/templates/tools/tests/test_hook_git_progetto.py` (nuovo, 3 prove). Prove: 8 su 8 con quelle dei plugin e degli hook di sessione.

**Template:** nessuna.

## 2026-12-22 - M6a dell'audit: la ripresa iniettata non si ferma più al primo a capo

`memoria-sessione.py` tagliava la testa del file di ripresa all'ultimo a capo dentro lo spazio disponibile. Con la convenzione del paragrafo su riga unica un paragrafo lungo in testa faceva entrare quasi niente: dopo la compattazione di oggi in un progetto istanziato sono entrati 207 caratteri su 9.955, e l'agente è ripartito senza lo stato. La funzione nuova `taglia` preferisce l'ultimo a capo, poi l'ultima fine di frase, poi l'ultimo spazio, purché ognuno conservi almeno l'80% dello spazio, altrimenti taglia netto. Misura sul file di ripresa reale di un progetto istanziato, con `contesto(..., "compact")`: la parte di ripresa iniettata passa da 843 a 6.298 caratteri, il totale da 3.674 a 9.130, sotto il tetto di 10.000. L'avviso con le sezioni rimaste fuori resta, e chiede comunque di leggere il file per intero. Autotest 25 su 25, con tre casi nuovi: paragrafo lungo su riga unica, taglio a fine frase, confini di `taglia`. Il resto di M6 (presidio nel giro, gancio Stop, modulo unico di manutenzione, ancore di verifica-ripresa, archiviazione della cronologia) resta da fare.

**File:** `.claude/templates/tools/memoria-sessione.py`.

**Template:** nessuna.

## 2026-12-22 - M6b dell'audit: fuori-testa misura senza scrivere e ricorda ciò che si è già letto

`memoria-sessione.py fuori-testa` scriveva sempre l'elenco delle frasi in forma di decisione rimaste solo nella cronologia del file di ripresa, e sovrascriveva quello dello stesso giorno, comprese le righe già annotate. Ora `--check` conta senza scrivere ed esce 1 se ci sono candidate; `--chiudi <frammento>` segna come lette le candidate che lo contengono, in `_notes/recupero-ripresa/chiuse.txt`, e quelle non si ripropongono più; un elenco dello stesso giorno si archiviava con l'ora invece di sparire. L'avviso di apertura dice anche quante candidate ci sono, così il numero si vede a ogni ripresa senza lanciare niente: in un progetto istanziato sono 13, misurate con `--check` in 0,2 secondi. Autotest 27 su 27, con i due casi nuovi. Resta da aggiungere l'avviso in `chiudi`.

**File:** `.claude/templates/tools/memoria-sessione.py`.

**Template:** nessuna.

## 2026-12-22 - M6f dell'audit: un'ancora di memoria assente o inesistente non tace più

`verifica-ripresa.py` confrontava con HEAD l'ancora che `index.md` e `progress.md` dichiarano, ma se l'ancora mancava saltava il controllo, e un'ancora che nella storia non esiste passava come confrontabile. Nove progetti su undici non dichiaravano l'ancora nello snapshot, quindi il controllo che deve dire se lo stato letto per primo è più vecchio del codice non diceva niente. Ora un `index.md` senza «Commit di riferimento» e un'ancora che `git cat-file` non trova sono divergenze, con il rimedio nel testo. Provato su quattro progetti reali: uno ora segnala l'ancora mancante, gli altri tre segnalavano già lo snapshot indietro e continuano a farlo. Due prove nuove in `tests/test_ancore_ripresa.py`, 2 su 2. Non fatto: la parte di 6f sul `template_commit` inesistente, che non sta in questo strumento.

**File:** `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/tests/test_ancore_ripresa.py` (nuovo).

**Template:** nessuna.

## 2026-12-22 - M6d dell'audit: la fine del giro si ferma se il codice è cambiato e la memoria no

La regola `chat-non-e-memoria.md` chiede di scrivere work-log e file di ripresa nel giro in cui il lavoro nasce, e niente lo verificava: è il buco per cui il proprietario si trova a chiedere se tutte le parti della documentazione sono state aggiornate. L'hook Stop di progetto, che `memoria-sessione.py hook --livello progetto` riceveva già dal passo 8b, ora guarda un solo fatto: file non di prosa cambiati e non committati più recenti di `progress.md`, `index.md` e del file di ripresa, con un margine di un minuto. Se ci sono, restituisce `decision: block` con l'elenco degli ultimi cinque e la richiesta di scrivere la voce e la ripresa, oppure di dire in una riga che il giro non ha niente da registrare. Lo fa una volta per giro: con `stop_hook_active` il client segnala che l'agente sta già rispondendo a quel blocco, e l'hook tace. Si è scelto l'hook esistente invece di una voce nuova in `hook-progetto.json`, perché il passo 8b toglie ogni altro gruppo che chiama `memoria-sessione.py` e una seconda voce sarebbe sparita alla passata dopo. Prova in `tests/test_memoria_dovuta.py` sul comando vero: blocca, tace con `stop_hook_active`, tace dopo la scrittura del work-log. In Codex l'hook passa dal ponte come gli altri Stop; che Codex onori `decision: block` allo Stop non è provato qui.

**File:** `.claude/templates/tools/memoria-sessione.py`, `.claude/templates/tools/tests/test_memoria_dovuta.py` (nuovo).

**Template:** nessuna.

## 2026-12-22 - M6h dell'audit: la cronologia del file di ripresa si archivia solo se non porta decisioni

La cronologia sotto la prima linea del file di ripresa non si inietta mai, e in un progetto istanziato era arrivata a 49.170 caratteri. `memoria-sessione.py archivia-cronologia` la sposta in `_notes/ripresa-archivio/<data>.md` e lascia nel file di ripresa un rimando, dopo aver salvato una versione nello storico; si rifiuta, con uscita 1, finché `fuori-testa` trova frasi in forma di decisione rimaste solo lì, perché archiviare una decisione mai portata nella memoria è il modo più silenzioso di perderla. Autotest 29 su 29, con il caso del rifiuto.

**File:** `.claude/templates/tools/memoria-sessione.py`.

**Template:** nessuna.

## 2026-12-22 - M6e dell'audit: una sola definizione di commit di manutenzione

`lint-memoria.py` e `memoria-sessione.py` decidevano ciascuno da sé se un commit fosse lavoro da registrare o manutenzione del sistema di progetto: in un progetto istanziato i due commit «Strumenti di progetto aggiornati» del 2026-12-22 erano difetti per il primo e manutenzione per il secondo. La definizione, cioè l'espressione sull'oggetto del commit e i percorsi di sistema, sta ora in `.claude/templates/tools/manutenzione.py`; `memoria-sessione.py` la importa con la definizione locale come riserva, e `lint-memoria.py` la cerca nel progetto e riduce quei commit ad avviso. Il modulo è nella lista degli strumenti condivisi di `parita-client.json`, e `test-parita.py --tutte` resta verde. `verifica-ripresa.py` usa un criterio diverso, sui percorsi toccati e non sull'oggetto, e non è stato toccato.

**File:** `.claude/templates/tools/manutenzione.py` (nuovo), `.claude/templates/tools/memoria-sessione.py`, `.claude/templates/memoria-di-progetto/tools/lint-memoria.py`, `.claude/templates/parita-client.json`.

**Template:** nessuna.

## 2026-12-22 - M6c dell'audit: una decisione detta nel prompt riceve il promemoria di scriverla

Le decisioni che il proprietario prende in chat restavano nella sola conversazione finché l'agente non le scriveva, e una compattazione le perdeva: è il meccanismo della ripresa al ribasso del 2026-12-18. L'aggancio di progetto di `memoria-sessione.py` si registra ora anche su `UserPromptSubmit`, quinta voce di `AGGANCI_PROGETTO`, quindi il passo 8b lo porta in ogni progetto e il ponte lo porta in Codex. Quando il prompt contiene una forma di decisione («ho deciso», «d'ora in poi», «mai più», «mi raccomando», «non devi», «deve», «va bene il piano» e simili) l'hook aggiunge al contesto un promemoria di una riga: scrivere la decisione nello stesso giro in `_notes/punti-fermi.md` se privata o in `.claude/memory/decisions.md` se del progetto, e nel file di ripresa. Non legge e non salva il prompt. L'elenco delle forme è largo di proposito: un promemoria in più costa una riga di contesto, una decisione persa costa una sessione. Prova nuova in `tests/test_memoria_dovuta.py`: il promemoria compare per «D'ora in poi i commit li faccio io» e tace per «che ore sono?». Autotest 29 su 29; le quattro suite degli hook di progetto 10 su 10.

**File:** `.claude/templates/tools/memoria-sessione.py`, `.claude/templates/tools/tests/test_memoria_dovuta.py`.

**Template:** nessuna.

## 2026-12-22 - M6g dell'audit: in Codex il blocco dello Stop arriva e la memoria viene prima

Il ponte di Codex inoltrava soltanto il diniego di `PreToolUse`: il blocco dello Stop di progetto, quello di M6d, si perdeva, e Codex chiudeva il giro senza promemoria. Ora un `decision: block` allo Stop torna a Codex nella stessa forma, una volta sola, perché con `stop_hook_active` il ponte tace. I contesti degli hook arrivavano poi nell'ordine di esecuzione, e il riepilogo di `session-context.sh`, 6.343 caratteri da solo, spingeva punti fermi e ripresa verso il punto in cui il client tronca: `ordina_contesti` mette per primo e intero il blocco di `memoria-sessione.py` e accorcia gli altri sotto i 10.000 caratteri, dicendo in ciascuno che cosa ha tolto. Autotest del ponte 29 su 29, con tre prove nuove. L'aggiunta di `UserPromptSubmit` (M6c) ha reso rossa l'attesa di `test_parita_passata.py`, che contava quattro eventi Codex: aggiornata a cinque, e `test-parita.py --tutte` torna a 38 righe verdi su 38. Che Codex esegua davvero il blocco allo Stop resta da vedere in una sessione Codex vera. Non fatto della voce 6g: il controllo in `AGENTS.md` sulle marche dei punti fermi.

**File:** `.claude/templates/tools/codex-ponte.py`, `.claude/templates/tools/tests/test_parita_passata.py`.

**Template:** nessuna.

## 2026-12-22 - Lezioni L-006, L-032 e L-034 scritte nel template, ricevuta rimandata

Tre lezioni aperte nei progetti, lette dal registro di `lezioni-template.py raccogli`. La L-006 di un progetto istanziato: un progetto installato prima della separazione conservava `.claude/PROMPT-nuovo-progetto.md`, e `chiudi-sessione` lo prendeva per il bundle, lanciando controlli che fallivano sempre. `allinea-dal-template.py` ha ora il passo 1b con l'elenco `SOLO_BUNDLE`: una copia intatta esce come RIMOSSO e con `--rimuovi` sparisce, una copia cambiata resta come LOCALE con una nota stampata. Due prove nuove in `tests/test_solo_bundle.py`, che passano insieme alle tre suite di allineamento, 10 su 10; una corsa a vuoto su un progetto istanziato non stampa LOCALE. La L-032: una risposta pubblicata con l'account del proprietario era stata registrata come sua decisione; ora `chat-non-e-memoria.md` chiede che una decisione scritta porti la provenienza e che le risposte a domande di decisione restino bozze fino alla conferma, con il caso nella norma. La L-034: una dipendenza nata per un uso era stata estesa a un altro che non la richiedeva; ora `recupero-dei-fatti.md` lo vieta in una frase, con il caso nella norma. `chat-non-e-memoria.md` sale a 14.873 caratteri, sotto il tetto di 15.000 per file; il totale di progetto misurato da `misura-istruzioni.py` è 80.919 su 100.000. La L-033 la sta già recependo un'altra sessione, con modifiche non committate in `lezioni-recepite.json` e in `FONTI-E-ARTEFATTI.md`: per non mescolare i due lavori nello stesso file, i tre `recepisci` sono rimandati a dopo il suo commit, in coda come passo 04b.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_solo_bundle.py` (nuovo), `.claude/rules/chat-non-e-memoria.md`, `.claude/norme/chat-non-e-memoria.md`, `.claude/rules/recupero-dei-fatti.md`, `.claude/norme/recupero-dei-fatti.md`.

**Template:** nessuna.

## 2026-12-22 - M9a dell'audit: chiudi fa gli stessi controlli su Windows e su Linux

Le tabelle dei controlli di `chiudi-sessione.ps1` e `chiudi-sessione.sh` si scrivevano a mano e si erano separate: `lint-strumenti.py` e `check-visibilita.py` giravano solo su Windows, quindi un progetto chiuso da Linux poteva passare a pubblico senza il confronto fra visibilità dichiarata e reale. Aggiunti alla tabella Bash con gli stessi flag, `lint-strumenti` solo nel bundle e `check-visibilita` ovunque. `tests/test_chiudi_stessi_controlli.py` estrae i nomi dalle due tabelle e fallisce alla prima differenza: oggi 38 e 38, prima della correzione 38 e 36, quindi la prova misura il difetto. `bash -n` sul file è pulito. La forma più robusta del piano, un solo file di dati letto da entrambi gli script, resta da fare: la prova la sostituisce come guardia finché non c'è.

**File:** `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_chiudi_stessi_controlli.py` (nuovo).

**Template:** nessuna.

## 2026-12-22 - M9d dell'audit: Installa-Comandi non lascia più una copia a ogni corsa, e parte con un account solo

`Installa-Comandi.ps1` copiava il profilo PowerShell in un `.bak` con l'ora a ogni corsa, anche quando non cambiava niente: undici copie su questa macchina. Ora confronta il profilo risultante con quello letto, con confronto sensibile alle maiuscole, e se sono uguali non scrive e non copia; se cambia fa una sola copia `.bak`, sovrascritta. Estendendo `test-installatori-idempotenti.ps1` a questo installatore è emerso un difetto che c'era già: `Trova` restituiva un intero solo quando c'era un solo account, PowerShell srotola l'array di un elemento, e in modalità stretta `.Count` faceva cadere lo script, quindi su una macchina nuova con un account soltanto i comandi non si installavano. Corretto con `@()`. La prima stesura della prova passava il caso «non cambia il profilo» proprio perché entrambe le corse cadevano: l'ha fermata il caso «dice già allineato», che legge l'uscita. Prova completa: tutte verdi, comprese le tre nuove. Restano di 9d le estensioni a Installa-Plugin e Installa-Agenti.

**File:** `.claude/templates/agenti-terminale/tools/Installa-Comandi.ps1`, `.claude/templates/agenti-terminale/tests/test-installatori-idempotenti.ps1`.

**Template:** nessuna.

## 2026-12-22 - M9h dell'audit: un percorso della postazione tolto da un documento del pacchetto

`comunicazione-fra-sessioni.md` di agenti-terminale citava la radice Codex di un account di questa macchina con il percorso completo del profilo utente, in un file che la passata porta in ogni progetto. Sostituito con `<CODEX_HOME>`. Una ricerca con `git grep` sui file tracciati, escluso `_notes`, non trova altri percorsi del profilo utente.

**File:** `.claude/templates/agenti-terminale/comunicazione-fra-sessioni.md`.

**Template:** nessuna.

## 2026-12-22 - M9b dell'audit: gli hook tracciati non legano più il progetto a una macchina

Il frammento `settings.hooks.windows.json` di hooks-starter chiedeva di sostituire un segnaposto con il percorso assoluto del progetto e usava `powershell.exe` come interprete: copiato nel `settings.json` tracciato, rendeva il progetto inutilizzabile su un'altra macchina o su Linux, senza che l'hook dicesse niente. Il frammento è tolto; resta `settings.hooks.posix.json`, con `bash` e `$CLAUDE_PROJECT_DIR`, che vale così com'è anche su Windows, dove Claude Code esegue gli hook con Git Bash. README del pacchetto, riga di catalogo in `PACKAGES.md` e commenti di testa di due script `.ps1` dicono ora questo. `verifica-portabilita.py` segnala nei `settings*.json` tracciati i comandi di hook con un percorso assoluto della postazione o con PowerShell come interprete; due casi nuovi nell'autotest, superato. Misura sui progetti nominati dal piano: un progetto 9 rilievi, un altro progetto 5, un progetto istanziato 0, il template 0. La riscrittura dei loro `settings.json` è lavoro di progetto e resta proposta, non applicata. Nello stesso giro `check-catalogo.py` segnalava sette dichiarazioni del numero di voci ferme a 111 dopo le due righe nuove dei filoni: portate a 113 in `PACKAGES.md`, `feature-map.html` e `project-flow.html`; `RIFERIMENTO.md` e `COME-SI-USA.md` rigenerati, i tre controlli a zero.

**File:** `.claude/templates/hooks-starter/settings.hooks.windows.json` (tolto), `.claude/templates/hooks-starter/README.md`, `.claude/templates/hooks-starter/hooks/protect-sensitive-files.ps1`, `.claude/templates/hooks-starter/hooks/session-context.ps1`, `.claude/templates/PACKAGES.md`, `.claude/templates/tools/verifica-portabilita.py`, `docs/feature-map.html`, `docs/project-flow.html`, `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md`.

**Template:** nessuna.

## 2026-12-22 - Fine di M6g: un blocco del template in ogni AGENTS.md, anche in quelli già scritti

Codex non sa che gli hook di progetto non sono approvati, perché non girano e non dicono niente: senza approvazione non riceve né i punti fermi né la ripresa. Serviva un'istruzione in `AGENTS.md`, ma una frase aggiunta solo al modello `.claude/templates/AGENTS.md` sarebbe arrivata soltanto dove il passo 6b riesce a fondere il file del progetto con il modello. Il passo 8e nuovo di `allinea-dal-template.py` mantiene invece un blocco delimitato da due commenti HTML, il cui testo vive in `.claude/templates/agents-blocco.md`. Il blocco dice di riconoscere gli hook non approvati dall'assenza dei punti fermi nel contesto, e in quel caso di leggere da sé punti fermi e ripresa e di chiedere `/hooks`; dice anche di scrivere nel giro le decisioni dette in sessione. Il blocco si applica sopra il testo che il 6b ha già fuso, aggiornando la stessa voce, perché una seconda voce sullo stesso file avrebbe sovrascritto la fusione con la copia vecchia. Un `AGENTS.md` appena nato dal modello lo riceve nella stessa passata. Il caso l'ha trovato `test_hook_git_progetto.py`: la seconda corsa cambiava un file. Prove: `tests/test_agents_blocco.py`, 2 nuove, più le tre suite di allineamento, 12 su 12; `test-parita.py --tutte` 38 righe verdi.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/agents-blocco.md` (nuovo), `.claude/templates/tools/tests/test_agents_blocco.py` (nuovo).

**Template:** nessuna.

## 2026-12-22 - Revisione della memoria di sessione: otto rilievi corretti

`/code-review` di livello alto sui cinque strumenti della coda 03 ha trovato otto difetti veri, tutti corretti nel giro. `archivia-cronologia` spostava in archivio anche l'impronta che `verifica-ripresa.py --registra` scrive in fondo al file di ripresa, e la ripresa successiva smetteva di vedere i commit arrivati dopo: l'impronta ora resta nel file. Il rifiuto di archiviare guardava anche le candidate trovate nelle versioni compresse e nella testa oltre il tetto, e il conteggio all'apertura le chiamava «cronologia»: ora contano solo quelle della cronologia. Il promemoria delle decisioni nel prompt scattava su verbi comuni come «voglio», «deve», «sempre», «confermo», e avrebbe riempito i punti fermi di richieste ordinarie: resta sulle sole forme esplicite. L'hook Stop guardava tutti i file non committati, quindi una modifica vecchia fermava anche i giri di sola conversazione: ora l'inizio del giro si registra nella cartella `.git` a SessionStart e UserPromptSubmit e contano solo i file cambiati dopo; non contano i percorsi del sistema di progetto, come per `lint-memoria`; e un progetto senza nessun documento di memoria non viene fermato. `lint-memoria` scusava come manutenzione qualunque commit con un oggetto come «Allineamento», anche se toccava `src/`: la scusa vale solo se tutti i file sono del sistema di progetto, con `di_sistema` di `manutenzione.py`. In Codex il blocco di memoria poteva occupare 9.500 dei 10.000 caratteri e il riepilogo del gate arrivava troncato: il ponte riserva 2.500 caratteri agli altri hook quando ci sono, e la memoria accorciata dice di leggere i due file per intero. Prove: `tests/test_memoria_dovuta.py` riscritto, 5 su 5, con i casi della modifica vecchia, dei file di sistema, del progetto senza memoria e delle richieste ordinarie; `tests/test_archivia_cronologia.py` nuovo, 1 su 1; autotest di `codex-ponte.py` 30 su 30, con la riserva; `memoria-sessione.py --autotest` 29 su 29; `lint-memoria.py` su un progetto istanziato 0 difetti.

**File:** `.claude/templates/tools/memoria-sessione.py`, `.claude/templates/tools/codex-ponte.py`, `.claude/templates/memoria-di-progetto/tools/lint-memoria.py`, `.claude/templates/tools/tests/test_memoria_dovuta.py`, `.claude/templates/tools/tests/test_archivia_cronologia.py`.

**Template:** nessuna.

## 2026-12-22 - Il registro delle revisioni certificava file mai revisionati

`revisione-registro.py registra` scriveva da capo il registro con tutti i file di codice cambiati nell'albero. Registrando la revisione della coda 03, mentre altri tre agenti scrivevano nello stesso albero, ha segnato come visti 38 file, di cui 30 nessuno aveva revisionato; e una seconda revisione avrebbe cancellato la prima. Ora `--file` limita la registrazione ai file davvero revisionati, e le revisioni si sommano: un file resta registrato con la sua impronta finché una revisione nuova non lo riguarda, con la storia delle ultime cinquanta revisioni. Senza `--file` il comportamento è quello di prima, che resta giusto quando il diff è uno solo. Il registro del template è stato rifatto con gli 8 file della revisione della coda 03. Autotest con due casi nuovi, la registrazione limitata e le revisioni che si sommano: verde.

**File:** `.claude/templates/tools/revisione-registro.py`.

**Template:** nessuna.

## 2026-12-22 - Revisione della portabilità: due rilievi corretti

`/code-review` di livello alto sulla coda 05 e su `revisione-registro.py` ha trovato due difetti. `Installa-Comandi.ps1` dopo M9d teneva una sola copia del profilo, sovrascritta a ogni modifica: la seconda modifica perdeva il profilo com'era prima della prima installazione, comprese le definizioni scritte a mano che `-RimuoviVecchie` toglie. Ora il profilo originale resta in `.bak-originale`, che non si sovrascrive mai, `.bak` è lo stato prima dell'ultima scrittura e `-RimuoviVecchie` lascia anche una copia datata; a profilo invariato non si scrive e non si copia niente, come prima. `revisione-registro.py` ereditava le impronte di un registro della forma vecchia, che certificava tutto l'albero, e con queste le certificazioni false che la correzione doveva togliere: ora un registro senza storia delle revisioni non trasmette impronte, e il suo esito resta nella storia. Prove: `test-installatori-idempotenti.ps1` con un caso che rende vecchio due volte il blocco gestito e controlla che l'originale resti, tutte verdi; autotest di `revisione-registro.py` con il caso del registro vecchio, verde.

**File:** `.claude/templates/agenti-terminale/tools/Installa-Comandi.ps1`, `.claude/templates/agenti-terminale/tests/test-installatori-idempotenti.ps1`, `.claude/templates/tools/revisione-registro.py`.

**Template:** nessuna.

## 2026-12-22 - Plugin dichiarati uguale plugin installati, misurato (audit M3)

installa-plugin.py ora misura la distanza fra i plugin che il progetto dichiara e quelli installati, invece di limitarsi a tentare l'installazione all'apertura, e rimane un solo strumento per Claude Code e per Codex. `--check` esce con codice diverso da zero quando su un account manca un plugin dichiarato. `--tutti-gli-account` percorre `CLAUDE_CONFIG_DIR`, `~/.claude-account*`, `~/.claude`, `CODEX_HOME`, `~/.codex` e `~/.codex-account*` su Windows e Linux. Una cartella conta come account se porta le credenziali o il registro dei plugin, e quella predefinita entra soltanto se è l'unica: così la `~/.claude` inusata di questa macchina non produce un falso allarme. `--installa` installa in primo piano ciò che manca, e lo stesso modo, staccato dal processo, lo lancia l'hook di apertura. Un plugin installato non si reinstalla, quindi la seconda corsa non lancia comandi.

Il modo di misurare l'installato è cambiato su due punti. In Claude Code una voce di installed_plugins.json con scope project vale solo per il progetto che nomina, perché un'installazione di progetto fatta altrove qui non carica niente. In Codex non basta più una cartella nella cache: servono la cartella di versione e la tabella `[plugins."<id>"]` nel config.toml dell'account, cioè le due cose che `codex plugin add` scrive. Il ramo Codex lancia `codex plugin marketplace add` per i marketplace che la CLI non vede, poi `upgrade`, poi `codex plugin add` per ciascun plugin mancante, e verifica con `codex plugin list --json`. L'esito di un'installazione fallita si scrive in `_notes/plugin-installazione.json`, una voce per account, e si toglie quando l'installazione riesce. L'apertura successiva e `--check` lo riportano, mentre prima restava in un registro temporaneo. L'hook segna l'ora di apertura, e `--check` indica con /reload-plugins i plugin installati a sessione già aperta, che è il caso osservato su account3 alle 14:48Z.

La misura con Codex 0.172 è stata fatta su un CODEX_HOME e un marketplace locale di prova. Un progetto fidato rende visibili le tabelle [marketplaces] del proprio .codex/config.toml, un progetto non fidato no. `enabled = true` da solo non installa niente: l'installazione la fa `codex plugin add`. Il commento del passo plugin di allinea-dal-template.py riporta ora questo esito al posto dell'affermazione che non trovava riscontro su disco. Lo stato reale, letto in sola lettura con `--check --tutti-gli-account`: su tre account Claude, solo account3 ha i quattro plugin; ad account1 e account2 ne mancano tre; nessuno dei quattro account Codex ne ha uno. L'installazione sugli account non è stata lanciata: spetta al proprietario.

chiudi, sia in PowerShell sia in bash, lancia `--check --tutti-gli-account` come avviso che non ferma il commit, nella sezione «Plugin del progetto (avviso)». La matrice di parità ha la riga plugin-installati, con una prova Claude e una prova Codex in test-parita.py, e installa-plugin.py passa da strumenti_condivisi a quella riga. Il modello AGENTS.md nomina revisione-del-codice.md e chiede `/review` prima di proporre chiudi. L'autotest usa un CLAUDE_CONFIG_DIR e un CODEX_HOME finti, con CLI finte che scrivono su disco ciò che scrivono le vere; test_installa_plugin.py esercita il processo vero.

La revisione del diff ha trovato quattro rilievi, e il codice li ha confermati tutti e quattro. Il più grave riguardava la codifica. Su Windows, con l'uscita su file o in una pipe, Python scrive in cp1252, e la CLI di Claude Code stampa simboli che cp1252 non ha. `installa()` stampava il registro dei comandi prima di chiamare registra_esito, quindi un'installazione fallita dall'hook moriva con UnicodeEncodeError e l'errore non arrivava nel file di esito; per la stessa ragione `--check` lanciato da chiudi poteva fermarsi con un traceback. Adesso main imposta errors='replace' su stdout e stderr, senza cambiare la codifica, e l'esito si registra prima di stampare. La prova nuova di test_installa_plugin.py forza cp1252 e usa una CLI finta che fallisce stampando U+2718 e U+276F; se si toglie la sola riga di reconfigure, la prova cade con un traceback.

Il secondo rilievo: un esito di errore persistito restava nel file anche quando i plugin arrivavano per altra via, e più tardi veniva presentato come causa di un'assenza che non lo riguardava. Ora `--installa` aggiorna la voce anche quando non c'è niente da fare, l'hook la toglie quando non manca niente, e `--check` mostra un esito solo se riguarda almeno uno dei plugin che mancano adesso.

Il terzo: il suggerimento /reload-plugins si vedeva solo con un --check lanciato a mano, perché chiudi mostrava la sezione solo con uscita diversa da zero. Adesso i due chiudi la mostrano anche con uscita 0, quando il testo nomina /reload-plugins. Il timbro di apertura non sa se il ricaricamento è già avvenuto, e Claude Code non lascia traccia su disco di un /reload-plugins; per questo il messaggio ora dice «se non l'hai già fatto, lancia /reload-plugins» e non afferma più che i plugin non sono attivi.

Il quarto: la nuova versione impostava sempre CLAUDE_CONFIG_DIR o CODEX_HOME per il processo figlio, anche per l'account predefinito, mentre la versione precedente non lo faceva. In Claude Code quella variabile sposta la configurazione globale da ~/.claude.json a ~/.claude/.claude.json. Ora per la cartella predefinita la variabile si toglie, a meno che l'ambiente non la nomini già. La CLI finta registra l'ambiente che riceve, e un caso dell'autotest controlla che per l'account predefinito arrivi vuota. Ho rimesso a mano il vecchio comportamento sul primo e sul quarto punto: i casi corrispondenti cadono, l'autotest passa da 23 a 21 su 23, quindi i casi misurano davvero il difetto.

**File:** .claude/templates/tools/installa-plugin.py, .claude/templates/tools/tests/test_installa_plugin.py, .claude/templates/tools/allinea-dal-template.py, .claude/templates/AGENTS.md, .claude/templates/parita-client.json, .claude/templates/tools/test-parita.py, .claude/templates/tools/chiudi-sessione.ps1, .claude/templates/tools/chiudi-sessione.sh

**Template:** nessuna

## 2026-12-22 - Controlli di documentazione che diventano bloccanti (M7)

L'audit del 2026-12-22 aveva misurato che verifica-schede.py rispondeva «nessun difetto» proprio dove la documentazione era più rovinata. In un progetto di rete, con ventidue schede e nessun frontmatter di riconciliazione, la chiave `last-verified:` passava per canonica. index.md era diventato un diario di tremila righe con la fotografia dello stato alla riga 2813. In un progetto istanziato la tabella delle schede di index.md dichiarava un commit diverso da quello dei frontmatter, e nessuno strumento guardava i diagrammi. Il verificatore esce ora con codice 1 in sei casi. Il primo è una scheda strutturale (STACK, deployment, dev-testing, design-and-security, current-work, roadmap) senza covers-paths. Il secondo è la chiave non canonica `last-verified:` senza `last-verified-commit:`, che `--migra` rinomina quando il valore è un commit del repository, conservando byte e fine riga, e che una seconda corsa lascia invariata. Il terzo è un progetto con schede e nessuna con covers-paths non vuoto. Il quarto è un index.md che non apre con una sezione del modello entro la riga 40, che porta più di tre intestazioni datate (date numeriche e date a parole, fuori dai blocchi di codice) o che supera le quattrocento righe. Il quinto è la tabella generata fra i marcatori di index.md diversa dai frontmatter. Il sesto, con l'indice `.claude/context/diagrams/indice.json` presente, è un sorgente di diagramma non indicizzato o una voce senza file; le voci dell'indice si confrontano come schede. I documenti narrativi si esentano in `tools/schede-narrative.txt`, versionato, così che l'esenzione sia una scelta scritta.

Le schede superate restano informazione: su ventisette progetti accendere `--rigoroso` bloccherebbe tutto l'arretrato insieme. Il rigore mirato al commit è `--stage`, che fallisce se un file in stage ricade nei covers-paths di una scheda non anch'essa in stage. Fanno eccezione le schede che la voce di progress.md in stage dichiara verificate con «nessun cambio». `--tabella` scrive la tabella fra i marcatori passando da rigenera_sicuro. La prima volta tratta come strutturali le righe della tabella scritta a mano, quindi si ferma finché `--forza` non conferma, con la versione precedente archiviata; dopo, rigenerare non cambia niente. `--consegna` scrive il contenuto per `consegne-progetto.py deposita` con la chiave `verifica-schede:arretrato`. consegne-progetto.py accetta una `chiave` facoltativa: finché una consegna con la stessa chiave è pendente, un secondo deposito restituisce quella esistente con `gia_presente`, così che una passata ripetuta non moltiplichi le consegne. Il registro resta comunque append-only.

Nello stesso giro si è chiuso un difetto che falsava la misura aggregata. Lo strumento leggeva l'uscita di git con la codifica di sistema e cadeva con un traceback sui progetti con lettere accentate o simboli nel percorso, che l'audit contava come cov=-1. Una mutazione deliberata su ciascun controllo fa cadere almeno una prova. PROJECT-SYSTEM.md descrive i nuovi difetti nella sezione 4, l'indice dei diagrammi nella sezione 7 e la chiave delle consegne nella sezione 26.

La revisione del diff ha portato dieci rilievi, tutti confermati leggendo il codice e corretti nello stesso giro. Il più grave: `--stage` leggeva `git diff --cached --name-only` con core.quotepath acceso, e git stampava un file come `src/caffè.py` fra virgolette e in ottale, che nessun covers-path riconosceva. Il file usciva dal rigore senza una parola; ora ogni chiamata a git passa `-c core.quotepath=off`. Il secondo: `--consegna` non scriveva niente quando gli unici difetti non nominavano un file, cioè la forma o la tabella di index.md e l'aggregato senza covers-paths, mentre la corsa usciva con 1. Ora la consegna cita index.md o le schede prive di covers-paths, e dice quando non trova un file da citare. PROJECT-SYSTEM.md presentava `--stage` come un rigore applicato al commit, ma chiudi non lo chiama ancora: il testo ora lo dichiara, e la consegna non dice più che i controlli sono diventati bloccanti in chiudi. Il controllo della prima sezione di index.md scartava «Stato al 2026-12-22» e accettava «Statoxyz»: ora è un'espressione regolare sulle sezioni del modello, con data o qualificazione ammesse e con il nome precedente «Stato delle schede». Quest'ultimo è emerso dalla corsa in sola lettura su un progetto istanziato, che la prima versione più stretta faceva fallire. `--tabella` portava a CRLF un index.md con fine riga misti, e ora le righe fuori dalla tabella conservano il proprio terminatore. `--migra` migrava una data tutta cifre come 20261222 e cadeva su una scheda non UTF-8: migra solo un valore che il repository risolve in un commit, e salta con un avviso un file che non si decodifica. L'indice dei diagrammi percorreva lettera per lettera un covers-paths scritto come stringa, non contava nell'aggregato e non partecipava a `--stage`: ora rifiuta una stringa al posto della lista, si misura prima dell'aggregato ed entra nel rigore del commit. Un'esenzione narrativa spegneva anche una scheda con covers-paths, che ora si misura comunque con una riga che lo dice. L'assoluzione dal work-log riconosceva il nome per sottostringa, e «OLD-STACK.md» assolveva STACK.md: ora il nome deve comparire come parola intera, con il percorso relativo quando due schede portano lo stesso nome. In consegne-progetto.py il deposito con chiave cadeva per un qualunque errore del registro e cercava il doppione prima di validare il contenuto. Ora valida tutto prima, cerca il doppione fra le consegne leggibili e restituisce il numero di file illeggibili in `errori_registro`. Le prove sono 49 nell'autotest, 14 in tests/test_verifica_schede.py e 24 in test_consegne.py. Per ogni correzione, togliere il nuovo codice fa cadere almeno una prova.

**File:** .claude/templates/tools/verifica-schede.py, .claude/templates/tools/consegne-progetto.py, .claude/templates/tools/test_consegne.py, .claude/templates/tools/tests/test_verifica_schede.py, .claude/templates/tools/tests/test_resume_parity.py, .claude/PROJECT-SYSTEM.md

**Template:** nessuna

## 2026-12-22 - Il gate misura le decisioni e riconosce i settori

Fino a oggi lo stato «Gate in pari» misurava le voci viste e non quelle decise. registra_tornata scriveva come viste tutte le voci del catalogo, anche quelle dei settori mai attraversati, e così un progetto con 94 voci mai decise risultava in pari. Il riconoscimento dei settori, dal canto suo, esisteva solo come giudizio dell'agente dentro la skill gate-pacchetti e non lasciava traccia: ogni tornata ripartiva dall'impressione (audit del template, M4).

Il nuovo `.claude/templates/settori.json` lega ciascuno dei quindici settori di PACKAGES.md, con il titolo identico, a segnali misurabili in sola lettura. I segnali sono sei: file di codice tracciati, file per estensione (fra cui `.mmd` e `.drawio` anche sotto `.claude/`), file sotto cartelle nominate come `docs/` e `fonti/`, manifest di un progetto software, commit della storia e parole chiave. Le parole si cercano soltanto nella dichiarazione in testa a CLAUDE.md, cioè fino al secondo titolo di livello 2, perché le righe che il template aggiunge più sotto parlerebbero di ogni progetto allo stesso modo. Un settore è proposto quando almeno un segnale raggiunge la soglia. Il file dichiara anche il trigger di anonymization, cioè visibilità dichiarata e materia di terzi, le regole di incoerenza per diagrams e drawio-skill e gli elenchi degli stati speciali.

`verifica-pacchetti.py --settori` stampa per ogni settore misure, soglie, proposta, decisione registrata e voci ancora senza decisione. `--conferma-settore` e `--escludi-settore`, sempre con `--motivo`, scrivono nel registro la chiave `settori` con data di sistema e motivo. Lo strumento non riscrive una decisione identica e conserva il fine riga del file. Il debito del gate è diventato voci nuove del catalogo più voci dei settori pertinenti senza decisione. Pertinente è un settore confermato, oppure proposto dalle misure e non escluso. La riga del gate dice anche quante voci non sono mai state decise. `--registra-tornata --viste` scrive le voci davvero presentate accanto alla fotografia del catalogo e non al posto: la fotografia serve a riconoscere le voci nuove, e una voce di un settore escluso non deve tornare nuova per sempre.

Il registro accetta due stati nuovi, `di-sistema` e `di-account`. Il riepilogo ha la riga «Sempre disponibili» per le voci che non passano dal gate e per quelle registrate di-sistema, e la riga «Non portabili» per ciò che vive sull'account. `--migra-stati` stampa la proposta di conversione dei registri vecchi e non scrive niente. I plugin di plugin-progetto.json ne restano fuori, perché dal 2026-12-22 li dichiara il progetto.

Un rifiuto di diagrams o di drawio-skill si segnala da rivedere quando l'artefatto esiste e il motivo non lo nomina. Quando ricorrono insieme repository pubblico o condiviso e materia di terzi, la riga «Priorità anonymization» sale subito dopo quella del template finché il pacchetto non è adottato. `--matrice` restituisce in JSON la riga di un progetto per la futura matrice di allinea-tutti.

Misure lette dal vivo in sola lettura:
- un progetto istanziato risulta dovuto, con 88 voci su 109 mai decise di cui 35 nei settori pertinenti.
- un progetto di rete ha un rifiuto di diagrams da rivedere, con due file `.mmd`.

L'uscita è forzata in UTF-8, perché su una pipe di Windows usciva in cp1252 e le prove che la leggono in UTF-8 cadevano sul primo carattere accentato. La skill gate-pacchetti parte dall'uscita di `--settori` e registra settori, tornata con `--viste` e stati speciali.

La revisione del diff ha portato sei rilievi, tutti confermati alla lettura del codice.

La riga del gate diceva «tutte fuori dai settori pertinenti» anche quando i settori non erano stati misurati. Succedeva con settori.json assente o non valido, e con un titolo del catalogo senza voce in settori.json. Il debito non calcolato si leggeva così come nullo. gate() riporta ora `settori_misurati` e `senza_segnali`, e riga_gate lo dice in entrambi i casi. Il caricamento di settori.json fallito dentro gate() lascia i settori non misurati invece di far cadere il calcolo.

La riga «Sempre disponibili» metteva insieme tre cose: le voci di-account, già elencate fra i non portabili; l'elenco di-sistema di settori.json senza guardare la decisione, per cui craft-apps adottato compariva anche lì; voci che il gate conta come debito. Ora contiene solo le voci fuori dal gate e quelle registrate di-sistema.

`--viste` era scritto e mai letto. gate() lo usa ora per contare le voci pertinenti senza decisione che nessuna tornata ha presentato al proprietario. Una tornata con la stessa data e la stessa fotografia dell'ultima si fonde con quella, unendo le voci viste, invece di accodarsi.

La proposta di migrazione dava di-account a una voce adottata solo perché il nome era nell'elenco, oggi graphify, e il proprietario avrebbe perso un'adozione di progetto. Ora un'adozione si propone di account solo se il motivo registrato lo dice, con lo stesso criterio di non_portabili. I plugin dichiarati si leggono dal template indicato con `--template`.

Una decisione di settore malformata nel registro ora è un ValueError, che allinea-dal-template annota come conflitto, invece di un AttributeError che interrompeva la passata.

Restano fuori dai file di questa milestone due correzioni. La prima è il wrapper Codex della skill, che va rigenerato. La seconda è il caricamento di settori.json da HEAD in allinea-dal-template, che oggi lo legge dall'albero di lavoro: il disallineamento con il catalogo pubblicato ora almeno si vede nella riga del gate.

Prove: test_settori_gate.py ha 13 prove, 3 delle quali aggiunte con la revisione. Le suite del gate, cioè test_settori_gate, test_gate_dovuto, test_package_instances e test_adopzioni_normative, danno 49 passate.

**File:** `.claude/templates/settori.json`, `.claude/templates/tools/verifica-pacchetti.py`, `.claude/skills/gate-pacchetti/SKILL.md`, `.claude/templates/tools/tests/test_settori_gate.py`

**Template:** nessuna.

## 2026-12-22 - La passata non si ferma più per una voce estranea del registro dei pacchetti

La passata a vuoto su tutti i progetti ha trovato un solo progetto interrotto, con `ValueError: origine fuori dal pacchetto adottato: anonymization`. Il suo registro elencava fra i file di anonymization lo strumento condiviso `check-visibilita.py`, e `verifica-pacchetti.py piano()` alzava un'eccezione che fermava l'intera passata: quel progetto non aveva ricevuto né la memoria di sessione né i plugin di progetto né il blocco di AGENTS.md. Ora un'origine fra gli strumenti condivisi si salta, perché la consegna la fa già il passo degli strumenti condivisi; un'origine estranea, se il chiamante la raccoglie, ferma solo quella voce e la passata la riporta come conflitto con la ragione. Senza chi raccoglie, l'errore resta quello di prima. Sulla passata a vuoto del progetto il rapporto arriva in fondo. Nello stesso giro un rilievo della revisione di M4 fuori dai file di quella milestone: `allinea-dal-template.py` passava al gate il catalogo letto dalla versione pubblicata e i segnali dei settori letti dall'albero di lavoro accanto allo strumento; ora li legge entrambi dalla versione pubblicata, e finché `settori.json` non è committato il gate dice che i settori non sono misurati. Prove: `tests/test_piano_pacchetti.py`, 2 nuove, e le suite di allineamento, 27 su 27.

**File:** `.claude/templates/tools/verifica-pacchetti.py`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_piano_pacchetti.py`.

**Template:** nessuna.

## 2026-12-22 - Il controllo delle schede sullo stage entra in chiudi, il modello di index.md ha i marcatori

Due interventi che la revisione di M7 aveva lasciato fuori dai propri file. `chiudi`, in PowerShell e in bash, dopo aver preparato lo stage e dopo i presidi di identità e segreti lancia `verifica-schede.py --stage` dove il progetto ha `.claude/context`: se un file in stage è coperto da una scheda che non entra nello stesso commit, toglie lo stage e si ferma, salvo la voce di work-log che dice «nessun cambio» per quella scheda. Fino a oggi `--stage` esisteva ma andava lanciato a mano, e PROJECT-SYSTEM.md lo dichiarava. Il modello `.claude/templates/memory/index.md` porta la tabella delle schede fra i marcatori `verifica-schede:tabella`, con le colonne che lo strumento genera: senza, la prima `--tabella` su un progetto nuovo si fermava sulle righe scritte a mano. Provato su una copia del modello in un repository di prova: la tabella si scrive fra i marcatori. `tests/test_chiudi_stessi_controlli.py` ha una prova nuova che confronta gli strumenti lanciati sullo stage nei due script, 2 su 2; `bash -n` e il parser di PowerShell senza errori.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/memory/index.md`, `.claude/templates/tools/tests/test_chiudi_stessi_controlli.py`.

**Template:** nessuna.

## 2026-12-22 - Due suite rosse da prima, riallineate al comportamento deciso

`tests/test_chiudi_linux.py` falliva su Windows con codice 127 in sei prove: simula una macchina Linux con un PATH separato da due punti, git e pgrep finti in bash e percorsi POSIX, e su Windows il bash trovato non li riceve, quindi esce prima di arrivare a `chiudi`. Il rosso non misurava lo script. Lanciata in WSL Ubuntu, la suite passa 6 su 6, compreso il nuovo controllo delle schede sullo stage; su Windows ora si salta con la ragione scritta, e gira su Linux e macOS. `tests/test_session_alignment.py` falliva in due prove dei launcher. La prima ragione era che la cartella della prova non era un progetto istanziato, e dal 2026-11-17 la cassetta si apre solo dove c'è `.claude/PROJECT-SYSTEM.md`. La seconda era che la prova leggeva la scheda del partecipante dopo l'uscita dell'agente, quando il launcher l'ha già congedata e la pulizia ne ha tolto la cartella, per la stessa decisione. Ora la cartella di prova porta il marcatore, l'agente finto legge la scheda mentre gira e la prova verifica anche che dopo l'uscita la cartella non ci sia più. Esito: 23 su 23.

**File:** `.claude/templates/tools/tests/test_chiudi_linux.py`, `.claude/templates/tools/tests/test_session_alignment.py`.

**Template:** nessuna.

## 2026-12-22 - Revisione dell'allineamento: sette rilievi, tutti corretti

`/code-review` di livello alto sulla coda 01 e sui file di allineamento toccati in serata ha portato sette rilievi importanti. Li ho confermati sul codice uno per uno e corretti tutti. Il blocco del template in AGENTS.md si leggeva dall'albero di lavoro: con `agents-blocco.md` non ancora committato, una passata avrebbe scritto in ogni progetto un testo che nessuna versione pubblicata contiene. Ora viene dalla versione pubblicata, come `plugin-progetto.json` e `hook-progetto.json`, che avevano lo stesso difetto. La seconda applicazione del blocco, quella pensata per un AGENTS.md appena creato da codex-parita, trovava la voce di codex-parita e la aggiornava in memoria senza scrivere: il file restava senza blocco fino alla passata successiva. Ora quella seconda chiamata parte dal file su disco. Un conflitto del passo 6b su AGENTS.md lasciava che il passo 8e scrivesse comunque il file e lo dichiarasse consegnato: ora il file resta com'è e il blocco entra nella proposta `.conflitto`. Gli hook di git si scrivono sempre in LF, perché un file estratto con autocrlf conservava il CRLF e `set -eu` si fermava su sh. Un hook di primo livello scritto dal progetto e mai uscito dal template si dichiara LOCALE invece di dare un conflitto a ogni passata. Nel piano dei pacchetti uno strumento condiviso elencato fra i file di un pacchetto non si scarta più: si istanzia, e se il passo degli strumenti condivisi l'ha già valutato con la stessa origine non si ripete. Una decisione di settore malformata nel registro non ferma più l'intera passata, perché si valida solo dove si legge. Prove nuove: `tests/test_agents_blocco.py` passa da 2 a 7 casi, costruiti su una copia del template con il blocco committato, compreso il caso senza modello in cui AGENTS.md nasce da codex-parita. Ho verificato a mutazione che le prove dell'hook proprio e della seconda applicazione falliscono se si rimette il codice vecchio. Suite di allineamento: 31 passate su 33. Le due cadute vengono dal lavoro in corso di M5 su `codex-parita.py`: l'indice delle capacità in AGENTS.md compare solo alla seconda passata, e va corretto prima che M5 entri in coda.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-pacchetti.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/tests/test_piano_pacchetti.py`.

**Template:** nessuna.

## 2026-12-22 - Ciò che le milestone M3 e M4 avevano lasciato fuori dai propri file

Il catalogo dei pacchetti riceve le correzioni chieste dalla revisione di M4. La voce `diagrams` rendeva con il browser di sistema: ora dichiara chrome-headless-shell di Playwright, che è ciò che `render-diagrams.mjs` cerca per primo, e si propone per ogni file `.mmd` del progetto, non solo per quelli sotto `.claude/context/diagrams/`. `craft-apps` dice di non passare dal gate, perché è di sistema. Le installazioni di `anatomy` e `hallmark` perdono `-g` e si fanno dalla radice del progetto, così la skill sta nel progetto e non nell'account. `graphify` e `codebase-memory-mcp` si propongono anche quando servono un grafo, i flussi fra le parti o l'architettura. Il settore di ogni titolo resta coperto da `settori.json`, 13 prove su 13, e il README è allineato. Le descrizioni di `installa-plugin.py` nel catalogo e in `riferimento-voci.json` aggiungono che `--check` verifica ogni account. Nuovo passo 5c della passata: se git non ignora `_notes/` nel progetto, si aggiunge la riga a `.gitignore`, perché `installa-plugin.py` vi scrive esiti con nomi di account. La prova dice che la riga arriva una volta sola e che una seconda passata non cambia niente; senza il passo fallisce. `chiudi-sessione.ps1` aveva la copia di lavoro in LF mentre `.gitattributes` chiede CRLF, e git lo segnalava a ogni operazione: la copia è ora in CRLF, e il diff contiene solo le righe cambiate davvero.

**File:** `.claude/templates/PACKAGES.md`, `.claude/templates/riferimento-voci.json`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/chiudi-sessione.ps1`.

**Template:** nessuna.

## 2026-12-22 - Prove degli strumenti su Linux: misurate in WSL, poi a ogni push (9f)

Ho lanciato l'intera suite di `.claude/templates/tools/tests` su Linux, in WSL Ubuntu, con pytest preso da un ambiente virtuale temporaneo dentro WSL, senza installare niente nel sistema. Esito: 211 passate, 8 saltate, 5 cadute. Quattro cadute vengono dal lavoro ancora in corso di M5, cioè l'indice delle capacità che compare in AGENTS.md alla seconda passata, e cadono uguali su Windows. La quinta era un difetto vero della portabilità: `passata-in-sospeso.py` riconosceva le cartelle temporanee solo da un segmento `temp`, e su Linux una prova sotto `/tmp` contava come progetto da rimisurare. Ora una funzione `temporanea()` riconosce le cartelle Temp di Windows, `/tmp`, `/var/tmp`, le cartelle temporanee di macOS e la radice temporanea del sistema in uso. La prova, che indovinava cercando «temp» anche nel nome del test, ora verifica la funzione su percorsi espliciti dei due sistemi e passa su entrambi. Per non affidare più la misura a una corsa a mano, `.github/workflows/prove-strumenti.yml` lancia la stessa suite su ubuntu-latest e windows-latest a ogni push e a ogni richiesta di unione, con la storia completa che serve alle fusioni a tre vie. La prima corsa vera si vedrà dopo il push; la simulazione di un clone pulito in WSL non è stata eseguita. Nello stesso giro `lint-strumenti.py` ha trovato una lambda in `verifica-pacchetti.py`, ora sostituita da una funzione: nessun riscontro.

**File:** `.github/workflows/prove-strumenti.yml`, `.claude/templates/tools/passata-in-sospeso.py`, `.claude/templates/tools/tests/test_session_alignment.py`, `.claude/templates/tools/verifica-pacchetti.py`.

**Template:** nessuna.

## 2026-12-22 - Installa-Plugin nella prova di doppia esecuzione (9d)

`test-installatori-idempotenti.ps1` copriva gli installatori di Claude, di Codex e dei comandi, non quello dei plugin. Il caso nuovo mette in testa al PATH un comando `claude` finto che scrive il registro `plugins/installed_plugins.json` come il gestore vero e conta le chiamate, poi lancia `Installa-Plugin.ps1` due volte su un profilo temporaneo. La prima corsa installa con una sola chiamata, la seconda non chiama il gestore e non cambia nessun file dell'account. La suite intera passa, 16 casi su 16. Il ramo Codex dell'installatore legge lo stato con `codex-plugin-stato.py` e resta da provare con un gestore finto anche lui; `Installa-Agenti.ps1` orchestra gli altri installatori e scarica il template, quindi la sua doppia esecuzione resta da fare su una macchina di prova. La copia di lavoro della prova era in LF contro il CRLF dichiarato da `.gitattributes`; ora è in CRLF.

**File:** `.claude/templates/agenti-terminale/tests/test-installatori-idempotenti.ps1`.

**Template:** nessuna.

## 2026-12-22 - M11 dell'audit: un controllo che nessun micro-sviluppo chiuda con un raccordo dimenticato

L'audit ha trovato funzionalità complete nel codice e incomplete nei raccordi: uno strumento senza la riga di parità fra Claude Code e Codex, una skill che nessun indice nomina, un controllo senza prova, un lavoro che il work-log non racconta. I controlli esistenti guardano ciascuno un pezzo, e sull'intero albero. Il nuovo `.claude/templates/tools/nuovi-strumenti.py` guarda soltanto ciò che il giro ha toccato e chiede per ciascuna unità i quattro raccordi insieme. Guarda i file aggiunti o cambiati rispetto a HEAD, compresi i non tracciati; con `--stage` guarda solo lo stage. Per uno strumento chiede quattro cose. La parità è la voce in `copertura_speciale` o in `strumenti_condivisi` di `parita-client.json`, come chiede `verifica-parita.py` per `tools/` e `agenti-terminale/tools/`, oppure la riga `hook-progetto` per uno script di hook. L'indice è la riga generata in `docs/RIFERIMENTO.md` o `tools/README.md` per gli strumenti di sistema; per quelli di pacchetto è il README del pacchetto, `PACKAGES.md` o `riferimento-voci.json`. La prova è un `--autotest` accettato come argomento, oppure un'altra prova che ne cita il nome. Il work-log vale solo con le righe aggiunte a `progress.md` nello stesso perimetro: una menzione già committata non conta. Per una skill chiede il wrapper Codex sotto `.agents/skills/`, la voce `skill:` o `pacchetto:` di `riferimento-voci.json` e il work-log. Una lezione nuova non ancora recepita dal template è un avviso, perché aperta è lo stato normale di una lezione appena nata. Diventa lacuna se nessun campo **Template:** del work-log dello stesso perimetro la cita. In un progetto istanziato restano fuori le copie del template, le skill di sistema e le skill dei pacchetti. L'indice diventa `CLAUDE.md`, `AGENTS.md` o `tools/README.md`, e la parità si chiede solo per le skill.

La revisione ha portato sei rilievi, verificati uno per uno sul codice; cinque riguardano lo strumento e uno il raccordo con `chiudi`. Il primo era vero. Per scartare le rinormalizzazioni si usava `git diff -w`, che ignora anche l'indentazione, così un `print` uscito dal ramo di un `if` spariva dal perimetro. Ora si usa `--ignore-cr-at-eol`, e un caso dell'autotest lo prova: con `-w` rimesso cade. Il secondo era vero. I controlli `test-*.py` di `tools/` venivano scambiati per prove e scartati, mentre `verifica-parita.py` chiede la riga anche per loro e `chiudi` li lancia. Ora è una prova solo ciò che sta in `tests/` o comincia per `test_`. Un `test-*.py` riceve le richieste di parità, indice e work-log, e fa da prova a sé stesso; come corpus delle prove resta valido, escluso il file stesso, perché un controllo che si nomina nel proprio docstring non è la prova di niente. Il terzo era vero. In un progetto le skill dei pacchetti installate in `.claude/skills/` passavano per skill proprie, e un allineamento avrebbe fermato `chiudi`. Ora si escludono i nomi presenti in `.claude/templates/<pacchetto>/skills/<nome>/`. Il quarto era vero nella sostanza e in parte smentito. La prova si riconosceva dalla sola sottostringa `--autotest`, quindi la soddisfacevano un commento o una tabella di `chiudi`. Ora la regola `ACCETTA_AUTOTEST` riconosce l'argomento accettato: argparse, i confronti su argv, `[switch]$Autotest`, il ramo di un case in shell. È provata con dodici casi positivi e negativi. Sul repository manca solo per `chiudi-sessione.sh` e per i `test-*.py`, che lanciano l'autotest di altri strumenti; per i `test-*.py` vale la regola della prova di sé stessi. Il rilievo includeva anche `codex-ponte.py`, `presidio-segreti.py`, `stato-magazzino.py` e `pulisci-scratchpad.py`, e lì è smentito: accettano davvero l'argomento con `argv[:1] == ["--autotest"]` o con argparse. Il quinto era vero. Sotto le cartelle di `verifica-parita.py` la parità valeva anche per un percorso citato soltanto nella prova di un'altra riga. Ora vale solo ciò che quello strumento accetta, e un caso dell'autotest lo prova. Il sesto era vero e riguarda il raccordo con `chiudi`, fuori dal mio perimetro. Le righe proposte per `chiudi` non avrebbero trovato lo strumento nei progetti, perché lì `chiudi` cerca solo in `tools/` e `scripts/`. La proposta è corretta con l'eccezione `anche` già usata per `codex-parita.py`.

Misura in sola lettura dopo la correzione, mentre altre sessioni scrivevano. Sull'albero del template: 34 unità, 15 lacune, 2 avvisi. Sono lacune vere: strumenti senza prova, strumenti nuovi di altre sessioni senza indice e work-log, modifiche che il work-log non nomina. Su un progetto istanziato: 2 unità, 8 lacune, 6 avvisi, cioè due strumenti propri senza prova e cinque lezioni nuove non citate. Uno strumento di pacchetto senza riga di parità, 99 su 122, dà un avviso e non una lacuna, perché il contratto di `verifica-parita.py` non la chiede. Prove: autotest 44 su 44 e `tests/test_nuovi_strumenti.py` 7 su 7, con codici di uscita, idempotenza, modo `--stage` e cambio di sola indentazione. Restano da fare tre raccordi: la riga di parità, le righe nelle tabelle di `chiudi` e la rigenerazione di `docs/RIFERIMENTO.md`.

**File:** `.claude/templates/tools/nuovi-strumenti.py` (nuovo), `.claude/templates/tools/tests/test_nuovi_strumenti.py` (nuovo).

**Template:** nessuna.

Integrazione in `chiudi`, nello stesso giro: `nuovi-strumenti.py --autotest` entra fra i controlli bloccanti del solo template, nei due script; il controllo vero sullo strumento toccato entra come avviso, nella sezione «Raccordi degli strumenti toccati», perché il template ha oggi 15 lacune e un progetto misurato 8, e un controllo bloccante dal primo giorno fermerebbe ogni chiusura. Diventa bloccante quando le lacune sono chiuse, su decisione del proprietario.

## 2026-12-22 - Prove per due lacune trovate da nuovi-strumenti: manutenzione.py e gli hook di hooks-starter

`nuovi-strumenti.py`, lanciato sull'albero del template, ha segnalato senza prova `manutenzione.py` e i due hook di hooks-starter toccati dalla revisione di portabilità. `tests/test_manutenzione.py` fissa i casi di confine della definizione condivisa e ha trovato subito un difetto vero. Le voci di `SISTEMA` che sono file, come `AGENTS.md` o `.claude/settings.json`, valevano come prefisso: `AGENTS.md.conflitto`, cioè una proposta di fusione che il progetto deve decidere, risultava sistema e non chiedeva una voce di work-log. Ora una voce che finisce con la barra è una cartella e vale come prefisso, le altre valgono solo per intero. Prove: 3 su 3, `test_memoria_dovuta.py` e l'autotest di memoria-sessione, 29 su 29, restano verdi. `tests/test_hooks_starter.py` lancia `protect-sensitive-files` e `session-context` nella forma PowerShell su Windows e nella forma bash su Linux con gli stessi ingressi: dieci percorsi con il verdetto atteso, un ingresso non leggibile che deve passare, e la stampa del punto di ripresa da `index.md`. Esito: 12 su 12 su Windows e 12 su 12 in WSL.

**File:** `.claude/templates/tools/manutenzione.py`, `.claude/templates/tools/tests/test_manutenzione.py`, `.claude/templates/tools/tests/test_hooks_starter.py`.

**Template:** nessuna.

## 2026-12-22 - Prova per lint-memoria del pacchetto memoria-di-progetto

Terza lacuna segnalata da `nuovi-strumenti.py`. `tests/test_lint_memoria.py` costruisce un repository con il work-log e la copia di `manutenzione.py` nella posizione dei progetti, e committa con date fissate, perché il controllo confronta le date. Tre casi: un commit «Strumenti di progetto aggiornati» che tocca solo `.claude/rules/` non è un difetto; lo stesso oggetto su `src/` resta codice senza voce; un commit coperto da una voce della stessa data non dà difetti. Verificato a mutazione: rimettendo la scusa per il solo oggetto, il secondo caso cade. Esito: 3 su 3.

**File:** `.claude/templates/tools/tests/test_lint_memoria.py`.

**Template:** nessuna.

## 2026-12-22 - Legami fra filoni, pacchetti e regole, e vault come grafo

L'audit del giorno ha misurato quello che il proprietario aveva visto nel vault del template: fra i documenti di `docs/` c'erano 7 collegamenti Markdown veri su 33 nodi, con 25 orfani, perché i documenti si citano fra apici inversi e Obsidian traccia un arco solo per un collegamento. L'indice dei filoni dava ancora aperta l'apertura del vault in Obsidian, che il README del pacchetto vault-di-progetto registrava come osservata dal 2026-11-17. Quattro righe dell'indice avevano un settore che il catalogo non ha («Economia e fondamenta» e «Documenti e conoscenza»). Tre documenti non li raggiungeva nessun indice.

I legami si dichiarano ora una volta sola, in `docs/filoni.json`. Per ogni filone il file dà identificativo, tema, stato chiuso fra aperto, chiuso e osservazione, il testo della colonna Stato, i settori presi dai titoli del catalogo con una nota dove il settore manca o è provvisorio, i documenti, e i pacchetti, le skill, le regole e gli strumenti a cui il filone è legato. Il nuovo strumento `legami-filoni.py` ne genera la tabella dell'indice fra marcatori e un blocco «Legami» in coda ai documenti dei filoni. Il blocco contiene collegamenti verso l'indice, i pacchetti, le skill, le regole, gli strumenti e i filoni dello stesso settore. Dove c'è il vault, lo strumento scrive anche le note di `_vault/_legami/` nella forma di Obsidian e la nota delle mappe HTML. La scrittura passa da rigenera_sicuro, conserva il fine riga di ciascun file e si ferma se la tabella contiene una riga scritta a mano che il file dei dati non conosce. Il controllo segnala collegamenti rotti, risolti rispetto al repository; documenti di `docs/` che nessun indice raggiunge; doppie quadre in un file pubblicato; settori, pacchetti, skill, regole e strumenti che non esistono; documenti di filone senza rimando all'indice; tabella e blocchi cambiati a mano. La parte che non dipende dai filoni vale in ogni progetto, escluse le copie dei modelli, che puntano a documenti del solo template. Dopo la scrittura il grafo di `docs/` misura 141 archi e nessun orfano, con 110 riferimenti fra apici ancora convertibili. Per ora il blocco va solo nei documenti `docs/filone-*.md`, attraverso la chiave «blocchi» del file dei dati. I quattro documenti di filone con un altro nome lo riceveranno quando la chiave verrà tolta.

Il vault di progetto collega ora anche `.claude/templates`, `.claude/skills` e `.claude/rules`, come pacchetti, skill e regole, e `aggiorna` crea in un vault esistente i collegamenti che mancano. Sul vault del template ha aggiunto memoria, pacchetti, skill e regole, e la verifica è a zero. La cartella contesto manca perché il template non ha `.claude/context`, e una cartella assente non è un difetto. Il comando `cerca` si chiama ora `cerca-plugin`. I nuovi `trova` e `vicini` leggono i contenuti in sola lettura dalle cartelle vere, quindi senza Obsidian e senza dipendere dalle giunzioni. `presente` dice se Obsidian è installato: su questa macchina il programma sta sotto `Programs\Obsidian` dei dati locali e non nella cartella che il README indicava al gate, che non esiste. `verifica --avviso` elenca i problemi ed esce con zero, per un controllo di chiusura. La guida grafica legge i collegamenti della tabella generata invece di togliere gli apici, che da un collegamento avrebbero dato un nome di file sbagliato. Il passaggio di Obsidian attraverso le giunzioni nuove, quello attraverso un collegamento simbolico su Linux e la resa delle mappe HTML non sono stati osservati. Resta aperta la pendenza sulle due frasi del documento del filone memoria-e-vault che danno ancora per mancante l'apertura in Obsidian.

**File:** docs/filoni.json, docs/FILONI.md, docs/filone-*.md (solo il blocco generato), .claude/templates/tools/legami-filoni.py, .claude/templates/tools/tests/test_legami_filoni.py, .claude/templates/tools/guida-grafica.py, .claude/templates/vault-di-progetto/tools/vault-progetto.py, .claude/templates/vault-di-progetto/README.md.

**Template:** nessuna.

La revisione automatica di M8 non è partita, perché l'account non avvia subagent oltre l'80% della finestra di cinque ore; l'ho fatta a mano sul diff di `vault-progetto.py`. I collegamenti nuovi si aggiungono solo dove mancano, un oggetto che c'è e non è un collegamento ferma lo strumento invece di essere sostituito, e `trova` e `vicini` leggono soltanto. Nessun rilievo bloccante. Nello stesso giro ho applicato le correzioni che M8 aveva lasciato fuori dai propri file. In `docs/filoni.json` i blocchi «Legami» valgono per `docs/*.md`, e `legami-filoni.py --scrivi` li ha scritti nei quattro documenti di filone rimasti. Il collegamento rotto di `analisi-codice/README.md` ora punta a `COMPATIBILITA.md`. In `docs/filone-memoria-e-vault.md` l'osservazione in Obsidian del 2026-11-17 è registrata come fatta, non più come aperta. `chiudi` lancia `vault-progetto.py verifica --avviso` dove esiste `_vault`, e nel solo template `legami-filoni.py --check` e `--autotest`. Esito: `legami-filoni --check` a 0 difetti, le prove di `chiudi` su Linux in WSL 26 su 26 insieme alle prove nuove della serata.

## 2026-12-22 - M9d: Installa-Agenti provato due volte, e il profilo di shell passato all'installatore dei comandi

L'orchestratore richiama Installa-Claude, Installa-Codex, Installa-Comandi e Installa-Plugin, già provati uno per uno; mancava la corsa completa ripetuta. Scrivendo la prova è emerso un difetto. Installa-Agenti lanciava Installa-Comandi senza profilo, e `$PROFILE` di PowerShell non dipende da USERPROFILE ma dalla cartella Documenti dell'utente. Su un profilo isolato la corsa avrebbe quindi scritto nel profilo vero, e su una macchina con il profilo altrove non c'era modo di indicarlo. Installa-Agenti accetta ora `-ProfiloShell` e lo passa come `-Profilo`. Il caso nuovo di `test-installatori-idempotenti.ps1` lancia l'orchestratore due volte su due radici nuove, con Claude e Codex finti in testa al PATH e il profilo di shell nella cartella di prova. Dopo la seconda corsa nessun file delle due radici e del profilo è cambiato e il gestore dei plugin non è stato richiamato. Esito: 18 prove su 18. Il profilo PowerShell vero è rimasto quello del 2026-12-07. Resta fuori il ramo che installa Codex con npm quando manca, che in prova non si esercita perché il comando finto lo trova.

**File:** `.claude/templates/agenti-terminale/tools/Installa-Agenti.ps1`, `.claude/templates/agenti-terminale/tests/test-installatori-idempotenti.ps1`.

**Template:** nessuna.

## 2026-12-22 - M9g e M9e, i passi intermedi: interprete del processo in chiudi, passi manuali per Linux

Due voci di M9 sono lavori lunghi, il porting in Python degli orchestratori e l'installatore di macchina, e il piano prevede per ciascuna un passo intermedio piccolo. Il primo riguarda `chiudi-sessione.ps1`, che lanciava i propri autotest, il wipe e il resoconto con `powershell` scritto per nome. Su Linux quel nome non esiste, e su Windows con pwsh indicava un interprete diverso da quello in uso. Ora usa il percorso del processo corrente, letto con `(Get-Process -Id $PID).Path`, e solo se manca torna al nome: tre chiamate su tre, parser a 0 errori, `-Autotest` verde. Il secondo è una sezione del README di agenti-terminale, «Su Linux, finché manca l'installatore di macchina». Elenca i soli pezzi con una forma POSIX provata: il file `~/.config/template-claude-path.txt`, che tre strumenti leggono e nessuno scrive; il wipe per account secondo i cinque passi in testa a `session-end-wipe.sh`; `installa-chiudi.sh`; `installa-plugin.py --installa --tutti-gli-account`; il gancio globale con consenso. Dichiara anche i tre pezzi che restano scoperti: l'hook di fine sessione di Codex, la quarantena del wipe POSIX e i comandi brevi.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/agenti-terminale/README.md`.

**Template:** nessuna.

## 2026-12-22 - Indice delle capacità iniettato all'apertura (audit, M5)

L'audit aveva misurato che gli strumenti del template arrivano nei progetti ma nessun punto letto all'apertura dice dove trovarli, e l'agente ricostruiva a mano ciò che il progetto aveva già. Il nuovo strumento `capacita-progetto.py` legge soltanto fonti del progetto, cioè il registro dei pacchetti, il catalogo, il campo «come» del riferimento delle voci, le skill proprie, `tools/` e `.mcp.json`, e scrive `.claude/capacita.md`: una riga per pacchetto adottato nella forma bisogno, pacchetto, comando, e una tabella fissa per diagramma versionato, diagramma modificabile o di rete, diagramma per una pagina, grafo del codice, impatto di un oggetto e ricerca nella memoria, con lo stato registrato al gate. Le skill e i server dell'account restano fuori perché renderebbero l'indice diverso da una macchina all'altra. Il tetto è di 2.500 caratteri: quando i pacchetti sono molti si toglie il bisogno a tutte le righe, gli strumenti già nominati in CLAUDE.md non si ripetono, e quelli che non entrano si contano e si rimandano a `tools/README.md`. Misurato in sola lettura su venti progetti di una macchina, il più lungo è di 2.498 caratteri.

`memoria-sessione.py` inietta l'indice per primo, all'avvio, dopo un /clear e dopo una compattazione; dove il file non c'è ancora lo calcola senza scriverlo, e il calcolo di fuori-testa ne tiene conto. `misura-istruzioni.py` misura l'iniezione con la copia del progetto e la somma al totale della piattaforma, avvisando senza fermare quando la parte caricata supera la soglia, perché l'iniezione viene da `_notes/`. Per Codex, `codex-parita.py` scrive lo stesso file e lo porta in un blocco delimitato di AGENTS.md, sostituito a ogni corsa: dato che il suo controllo gira in chiudi in ogni progetto, la deriva dell'indice ferma la chiusura senza un passo nuovo. `cerca-pacchetto.py` legge il registro del gate e mostra le voci installate in testa con il modo d'uso, quelle rifiutate con data e motivo e le altre come disponibili; la sua skill si carica anche prima di un diagramma, di un grafo, di un'analisi del codice o di una ricerca nella memoria. La skill riprendi non è più a sola invocazione manuale, perché l'iniezione chiedeva all'agente di usarla. `lint-doc-references.py --inverso` segnala gli strumenti e le skill proprie che né CLAUDE.md né l'indice né `tools/README.md` nominano, e avvisa quando CLAUDE.md non rimanda a riprendi o ai punti fermi.

La matrice di parità ha la riga indice-capacita, con una prova per client nello stesso file di test, e copre i due strumenti nuovi delle milestone sui legami fra filoni e sugli strumenti nuovi. Restano da applicare la correzione della passata che oggi scarta il blocco quando un passo precedente ha già una voce per AGENTS.md, l'allineamento delle prove del ponte Codex al blocco nuovo e la rigenerazione del template stesso.

**File:** .claude/templates/tools/capacita-progetto.py, .claude/templates/tools/tests/test_capacita_progetto.py, .claude/templates/tools/memoria-sessione.py, .claude/templates/tools/misura-istruzioni.py, .claude/templates/tools/codex-parita.py, .claude/templates/tools/cerca-pacchetto.py, .claude/templates/tools/lint-doc-references.py, .claude/skills/cerca-pacchetto/SKILL.md, .claude/skills/riprendi/SKILL.md, .claude/templates/parita-client.json

**Template:** nessuna.

Integrazione, nella conversazione principale. La revisione automatica di M5 non è partita, perché l'account non avvia subagent oltre l'80% della finestra; ho letto a mano il diff di `codex-parita.py`, cioè il blocco unico fra marcatori, sostituito e mai aggiunto due volte, tolto quando l'indice manca, con il fine riga del file. Poi ho applicato le tre correzioni che M5 aveva lasciato fuori dai propri file. In `allinea-dal-template.py`, al passo 9, il blocco dell'indice si applica sopra la voce di AGENTS.md già calcolata da un passo precedente: senza, arrivava solo alla seconda passata. In `tests/test_codex_bridge.py` le due prove che passano per la passata accettano il ponte seguito dal blocco e l'esito ADATTATO; la terza, che non usa il generatore, resta com'era (in un primo momento l'avevo sostituita per errore e la prova è caduta). Sul template ho lanciato `codex-parita.py`, che ha scritto `.claude/capacita.md`, 1035 caratteri, e il blocco in AGENTS.md, e ha aggiornato i wrapper di cerca-pacchetto e della skill riprendi, togliendo `agents/openai.yaml`, che nasceva dal vecchio `disable-model-invocation`. Infine ho rigenerato `docs/RIFERIMENTO.md` e `docs/COME-SI-USA.md`. Esito: le quattro suite rosse della sera, cioè test_agents_blocco, test_codex_bridge, test_hook_git_progetto e test_parita_passata, sono a 21 su 21; `codex-parita --check` e `riferimento --check` sono verdi; `nuovi-strumenti.py` non ha lacune di indice. Decisioni aperte per il proprietario: se `lint-doc-references --inverso` entra in chiudi come avviso o come blocco, e se il conteggio dell'iniezione in `misura-istruzioni` deve fermare oltre la soglia invece di avvisare.

## 2026-12-23 - Il verde di chiudi -SoloControlli prevede la chiusura vera

Il triage notturno delle lezioni aperte verso il template ha classificato 289 lezioni distinte: 208 da attuare, 51 già attuate, 14 da decidere, 8 duplicati e 8 che non passano. Lo hanno fatto otto subagent in sola lettura; tre esiti «già attuata» verificati a campione sul testo sono confermati, e la proposta sta nel livello privato del template. Il difetto più ripetuto lo descrivono otto lezioni di cinque progetti: `-SoloControlli` diceva «Controlli verdi» e poi la chiusura vera si fermava. Usciva infatti prima di `verifica-milestone` e dei controlli sullo stage. Non vedeva quindi uno stage già pieno, una consegna del template in sospeso, un'identità locale mancante, un dato personale o un segreto nei file che sarebbero entrati, e ciascuno di questi costava al proprietario un giro. `verifica-milestone.py` ha ora l'opzione `--prova-chiusura`. Fa l'inventario della chiusura vera, poi copia l'indice in un file temporaneo, vi mette in stage i soli file del perimetro e lancia su quella copia, attraverso `GIT_INDEX_FILE`, i controlli che `chiudi` fa prima del commit: identità personali, segreti, schede. Lo stage vero non si tocca. Cerca gli strumenti nelle stesse cartelle di `chiudi`, cioè `tools/` e `scripts/` in un progetto e anche la copia dei modelli nel template. In una prima versione li cercava anche accanto a sé, e su Linux la prova ha mostrato che così girava un controllo che la chiusura vera non lancia. `chiudi-sessione.ps1` e `.sh` la eseguono con `-SoloControlli` quando ci sono cambi, e un esito rosso entra fra i controlli falliti. `tests/test_prova_chiusura.py` ha cinque casi: un cambio pulito che passa, un controllo sullo stage che fermerebbe il commit, lo stage già pieno, la consegna in sospeso, l'identità locale assente. Il primo e il secondo verificano anche che l'indice vero resti identico; a mutazione, cioè facendo scrivere la prova sull'indice vero, cadono. Esito: 5 su 5 su Windows, 22 passati in WSL insieme alle prove Linux di `chiudi`, l'autotest di `chiudi` verde. Su un progetto reale la prova ha trovato subito una consegna della passata di ieri in attesa di `chiudi-allineamento`, con l'indice del progetto invariato prima e dopo. Le otto lezioni si chiudono con `recepisci` quando `lezioni-recepite.json` non avrà più lavoro non committato di un'altra sessione; l'elenco è pronto nel livello privato.

**File:** `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/tests/test_prova_chiusura.py`, `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`.

**Template:** nessuna.

## 2026-12-23 - Il marcatore della consegna porta le impronte dei file consegnati

Secondo difetto per frequenza nel triage delle lezioni, segnalato da tre progetti. Il marcatore che la passata lascia in `.git/allineamento-in-sospeso.json` elencava i nomi dei file consegnati, e una cartella generata valeva per tutto ciò che conteneva. Un file che il progetto ritoccava dopo la passata, o un file nuovo del progetto sotto quella cartella, risultava allora ancora della passata, e `chiudi` chiedeva `chiudi-allineamento` per un lavoro che non era del template. In `allinea-dal-template.py` `segna_consegna` registra ora l'impronta SHA-256 di ogni file com'è dopo la passata, risolvendo le cartelle nei file che contengono, e somma le impronte di una corsa precedente non ancora committata. In `verifica-milestone.py` `consegna_in_sospeso` tiene in sospeso solo i file il cui contenuto coincide ancora con l'impronta. Un marcatore scritto prima di oggi, senza impronte, si comporta come prima. Prove: tre casi in `tests/test_prova_chiusura.py` (il file com'era consegnato resta in sospeso; quello ritoccato no; quello nato dopo sotto la cartella no) e uno completo in `tests/test_allinea_dal_template.py`, che fa la passata vera, ritocca un file consegnato e verifica che non sia più attribuito alla passata mentre gli altri lo restano. A mutazione, togliendo il filtro sulle impronte, i casi cadono. Esito: 56 su 56 su Windows e 54 più 2 saltati in WSL sulle tre suite.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/tests/test_prova_chiusura.py`, `.claude/templates/tools/tests/test_allinea_dal_template.py`.

**Template:** nessuna.

## 2026-12-23 - chiudi sa chiudere un'unione di rami in corso

Terzo difetto dal triage, descritto da due progetti. Con un'unione in corso, cioè con `MERGE_HEAD` presente, `verifica-milestone.py` vedeva uno stage già pieno e fermava la chiusura. L'unico modo di proseguire era allora un commit a mano fuori da `chiudi`, senza i suoi controlli. Git non ammette un commit parziale durante un'unione, quindi il perimetro corretto è lo stage dell'unione, preso così com'è. `verifica-milestone.py` ora riconosce l'unione: ferma la chiusura se restano conflitti non risolti; prende come perimetro i file in stage e lascia fuori, dichiarandole, le modifiche fuori dallo stage, comprese quelle di altre sessioni e la parte non in stage di un file in stage; rifiuta un `_notes/COMMIT-SCOPE.json` diverso dallo stage. In un'unione `stage_da_elenco` non aggiunge niente dal disco e verifica soltanto che lo stage coincida con il perimetro confermato. Lo stesso vale per `--prova-chiusura`. `chiudi-sessione.ps1` e `.sh` non lanciano più `git reset` su un errore durante un'unione, perché cancellerebbe lo stato dell'unione e con esso il lavoro di risoluzione. La forma bash prepara ora lo stage con `--prepara-stage`, come quella PowerShell, invece di farlo da sé con `git add`. Le prove del `git` finto di `test_chiudi_linux.py` imparano le due domande nuove, cioè se esiste `MERGE_HEAD` e che cosa c'è in stage. `tests/test_milestone_scope.py` ha sei casi nuovi su unioni vere. Un'unione risolta prende soltanto lo stage e lascia intatto il resto. Un conflitto ferma la chiusura. Un perimetro dichiarato diverso viene rifiutato. La chiusura completa produce un commit con due genitori, sia con PowerShell su Windows sia con bash su Linux, e lascia al loro posto il lavoro di altre sessioni. Un controllo che ferma il commit durante un'unione conserva stage e `MERGE_HEAD`, in entrambe le forme. A mutazione, cioè togliendo la guardia del reset, l'ultimo caso cade su entrambi i sistemi. Esito: le prove dell'unione 5 su 5 più 2 saltate su ciascun sistema; su Linux 64 passate e 3 saltate su quattro suite; l'autotest di `chiudi` verde.

**File:** `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/templates/tools/tests/test_chiudi_linux.py`.

**Template:** nessuna.

## 2026-12-23 - Il marcatore della consegna lo lascia solo la passata in blocco

Quarto difetto dal triage, il più ripetuto dopo il primo: cinque lezioni di quattro progetti. `allinea-dal-template.py --applica` lasciava `.git/allineamento-in-sospeso.json` anche quando lo lanciava il progetto stesso, come prescrive il `CLAUDE.md` di più progetti per riallinearsi. A quel punto `chiudi` si fermava e rimandava a `chiudi-allineamento`, che legge il registro delle corse in blocco e quella corsa non la conosce, e i file restavano bloccati fra i due strumenti. L'unica uscita era cancellare a mano il marcatore. Il marcatore ora lo scrive solo chi passa `--consegna`, cioè `allinea-tutti.ps1` nei due rami, locale e remoto: la copia del template sulla macchina remota si prepara a ogni corsa e riceve l'opzione con lo strumento. Un allineamento lanciato dal progetto è lavoro della sessione che l'ha lanciato, e `chiudi` lo committa insieme al resto. La prova delle impronte e della passata usa `--consegna` attraverso un attributo della classe di prova. Un caso nuovo verifica che senza l'opzione il marcatore non nasce e il perimetro di `chiudi` passa; a mutazione, cioè togliendo la condizione, cade. Il README degli strumenti riassume le quattro modifiche della notte su questo tema. Esito: 5 su 5 nella classe della consegna.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/allinea-tutti.ps1`, `.claude/templates/tools/tests/test_allinea_dal_template.py`, `.claude/templates/tools/README.md`.

**Template:** nessuna.

## 2026-12-23 - Le conferme di chiudi accettano solo s o n

Difetto L-109 di un progetto istanziato. Un Invio battuto mentre scorrevano i controlli diventava la risposta alla domanda di conferma. Una risposta qualunque diversa da s chiudeva la chiusura come annullata, senza dire che cosa era atteso. In `chiudi-sessione.ps1`, prima di chiedere, `Chiedi-SiNo` svuota il buffer della console, solo quando l'ingresso non è rediretto. Accetta s, si, y o yes per confermare; n, no o la risposta vuota per annullare, come dice `[s/N]`. Ogni altra risposta si richiede fino a tre volte, nominando il valore atteso. `chiudi-sessione.sh` fa lo stesso con `chiedi_si_no`, che scarta l'ingresso pendente solo se è un terminale. Le due domande, cioè la conferma del commit e quella sulle aree, passano di lì. La forma PowerShell resta tutta ASCII, come il resto del file che non ha BOM: la `ì` di «sì» la riconosce solo la forma bash. Prove: tre casi nell'autotest; un caso Windows in `tests/test_milestone_scope.py` che risponde «forse» e poi «s» e ottiene il commit; lo stesso in `tests/test_chiudi_linux.py`. A mutazione, con ogni risposta inattesa trattata come no, il caso Windows cade. Esito: autotest verde, 6 passate e 2 saltate su Windows, 22 passate e 5 saltate in WSL. Resta da scrivere nelle norme di `git-commands-format` la parte in prosa della lezione.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/templates/tools/tests/test_chiudi_linux.py`.

**Template:** nessuna.

## 2026-12-23 - chiudi-allineamento mostra con che identità firma sulle macchine remote

Lezione L-072 di un progetto istanziato. Su una macchina condivisa il commit della propagazione porta l'identità git configurata lì, che può non essere quella del proprietario, e il riepilogo non lo mostrava. `chiudi-allineamento.ps1` ha ora `Firma-Progetto`, che legge `git var GIT_AUTHOR_IDENT` senza l'orario e il ramo corrente, per un progetto locale come per uno raggiunto via SSH. Per ogni progetto remoto con file da committare stampa sotto la riga del riepilogo «firma: nome <posta>, ramo», già nella corsa a vuoto, così l'identità si controlla prima di applicare. Un'identità non impostata si dice tale. La seconda metà della proposta, chiedere conferma quando `gh` mostra una richiesta di unione aperta su quel ramo, non è attuata: richiede `gh` sulla macchina remota e una domanda in mezzo a una corsa in blocco, e resta da decidere. Prova: un caso nell'autotest su un repository locale. Esito: 41 casi su 41.

**File:** `.claude/templates/tools/chiudi-allineamento.ps1`.

**Template:** nessuna.

## 2026-12-23 - Un file riportato a mano alla versione del template entra nel commit dell'allineamento

Lezione L-031 di un progetto istanziato, che il 2026-12-22 su undici progetti si era aggirata scrivendo a mano una corsa con esito RISOLTO. Un conflitto risolto riportando il file alla versione del template risultava UGUALE alla corsa successiva, non compariva fra i file scritti e restava fuori dal commit dell'allineamento. Quel commit prendeva il marcatore e lasciava fuori la risoluzione. `chiudi-allineamento.ps1` ora fa entrare nel proprio perimetro un file che il rapporto dichiara UGUALE e che è modificato rispetto a HEAD, ma solo se il suo contenuto coincide ancora con quello del template adesso. Il confronto usa `git hash-object` nel progetto, con i filtri di fine riga del progetto, e `rev-parse HEAD:<percorso>` nel template, quindi vale anche per un progetto raggiunto via SSH. Un file uguale alla corsa e cambiato dopo da un'altra sessione resta di quella sessione. Prove: due casi nell'autotest, uno per verso, su un template finto. Esito: 43 casi su 43.

**File:** `.claude/templates/tools/chiudi-allineamento.ps1`.

**Template:** nessuna.

## 2026-12-23 - chiudi mostra la firma vera e check-eol avvisa per i ps1 senza BOM

Due lezioni di un progetto istanziato, entrambe sulla stessa idea: ciò che si vede deve essere ciò che succede. L-071: su un albero condiviso la firma di un commit può venire dalle variabili `GIT_AUTHOR_NAME` e `GIT_AUTHOR_EMAIL`, mentre `chiudi` mostrava come autore la configurazione locale. Le due forme di `chiudi` mostrano ora `git var GIT_AUTHOR_IDENT` senza l'orario, e la configurazione locale solo se quello manca; il controllo che l'identità locale esista resta com'era. Prova Windows in `tests/test_milestone_scope.py`, con le variabili impostate e la conferma rifiutata; la `sed` della forma bash è stata verificata in WSL sullo stesso caso. L-089: Windows PowerShell 5.1 legge un `.ps1` senza BOM con la codepage ANSI, e un accento o un caporale diventano due caratteri sbagliati. `check-eol.py` ora avvisa, senza fermare, per uno script PowerShell con byte non ASCII e senza BOM. È un avviso perché la misura su quattro progetti di questa macchina ne ha trovati sei in uno, nove in un altro e due in un terzo, e un difetto nuovo li avrebbe fermati tutti. Nel template i file così erano tre, `chiudi-sessione.ps1`, `installa-instradamento.ps1` e la prova degli installatori, tutti con caporali in un commento: riportati all'ASCII con le virgolette. Prova in `tests/test_check_eol_ps1.py`: avviso solo per il file non ASCII senza BOM, nessuno per quello con BOM, per quello ASCII e per un Markdown, uscita zero.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/templates/tools/check-eol.py`, `.claude/templates/tools/tests/test_check_eol_ps1.py`, `.claude/templates/instradamento-modelli/tools/installa-instradamento.ps1`, `.claude/templates/agenti-terminale/tests/test-installatori-idempotenti.ps1`.

**Template:** nessuna.

## 2026-12-23 - Test-Anonymization: forma della cartella personale, uscita in UTF-8, modo a soli percorsi

Tre lezioni dello stesso progetto istanziato sullo strumento di anonimizzazione, più un falso positivo trovato misurandolo. L-157: il riconoscitore dei percorsi personali prendeva `/home/<qualcosa>` ovunque. In un'applicazione web con la rotta `/home` i circa 250 riscontri della categoria erano quasi tutti la rotta, e una categoria fatta di rumore insegna a non guardarla. Ora vuole la forma di una cartella personale: un disco Windows seguito da `Users` e un nome, oppure `/home` o `/Users` all'inizio di un percorso assoluto, cioè non dopo una lettera, un punto o un'altra cartella, con almeno un segmento dopo il nome. Sul template i riscontri «da valutare» scendono da 32 a 22, mentre i bloccanti restano 9, gli stessi di prima. L-153: con l'uscita rediretta, Python su Windows scriveva in cp1252 e si fermava alla prima emoji, e con una pipe davanti il censimento troncato sembrava concluso. Ora stdout e stderr si riconfigurano in UTF-8 all'avvio; non c'è una prova dedicata. L-155: `--solo-percorsi` stampa file e riga senza il valore e senza la riga, per contare in sessione senza portare a video ciò che si sta togliendo; è servita subito, per leggere i 9 bloccanti del template senza stamparli. Il falso positivo: le identità finte delle prove stanno su `example.invalid`, e il controllo le segnalava come caselle personali. Ora i domini riservati da RFC 2606 e 6761, `.invalid`, `.test` e `.localhost`, valgono come quelli di documentazione. Autotest: sette casi di percorso, tre positivi e quattro negativi, e un caso di dominio riservato; 31 casi e 0 errori. A mutazione, con il riconoscitore vecchio cadono i tre negativi che lo riguardano, e senza i domini riservati cade il loro caso.

Restano da decidere al proprietario i 9 bloccanti del template, che erano già presenti. Cinque sono numeri di telefono nelle prove degli agenti da terminale. Uno è l'indirizzo finto del workflow della CI, che ora non risulta più. Tre sono un nome di una sola parola dell'elenco privato, che non coincide con l'autore. Uno di questi tre sta in `docs/filone-frontend-non-generico.md`, che è in una coda di commit e non è ancora tracciato.

**File:** `.claude/templates/anonymization/tools/Test-Anonymization.py`.

**Template:** nessuna.

## 2026-12-23 - lint-md-tables guarda solo i Markdown che git vede

Lezione L-125 di un progetto istanziato. Il clone che analisi-codice scarica in una cartella ignorata contiene Markdown di terzi, con tabelle che la regola del progetto non prescrive. `lint-md-tables.py` percorreva il disco, lo esaminava e fermava la chiusura per file che nessun commit avrebbe contenuto. Gli strumenti tipografici, cioè `fix-accents.py` e `fix-missing-accents.py`, guardavano già soltanto ciò che git vede, e `fix-missing-accents.py`, citato dalla lezione, non va toccato. `lint-md-tables.py` chiede ora a `git ls-files --cached --others --exclude-standard` i Markdown sotto la cartella, e torna a percorrere il disco solo fuori da un repository. Misura sul template: i file esaminati scendono da 894 a 447. I 447 esclusi sono tutti ignorati da git, quasi tutti la copia di `_vault/`, e nessun file visibile a git è rimasto fuori; i difetti scendono da 4 a 2, perché due stavano in quei file ignorati. Prova in `tests/test_lint_md_tables_git.py`: una tabella rotta in una cartella ignorata non si esamina, la stessa tabella in un file del progetto sì. Con la versione precedente la prova cade.

**File:** `.claude/templates/tools/lint-md-tables.py`, `.claude/templates/tools/tests/test_lint_md_tables_git.py`.

**Template:** nessuna.

## 2026-12-23 - md-unwrap protegge i blocchi ::: e salta i sottomoduli

Due lezioni di un progetto istanziato. L-007: i sorgenti di `documento-genera.py` usano blocchi `::: schede` con un campo per riga. `md-unwrap` leggeva quelle righe come un paragrafo spezzato e le univa, e l'ultima scheda prima della chiusura non si riconosceva più. Il progetto si era difeso con un `.md-unwrap-ignore` nella cartella dei sorgenti. Ora un blocco aperto da tre o più due punti e chiuso da una riga di soli due punti almeno altrettanto lunga si tratta come recintato, con la stessa logica dei fence; un blocco annidato più corto non chiude quello esterno. L-005: `check-eol` saltava già le cartelle con un proprio `.git`, cioè sottomoduli e cloni, e `md-unwrap` no. Ora le salta anche lui quando percorre una cartella. Per `lint-doc-references.py`, che la lezione cita, la verifica sul codice dice che il difetto non si presenta: i documenti vengono da `git ls-files`, che di un sottomodulo elenca solo il riferimento, e i suoi tre `os.walk` stanno sotto `.claude/templates`. Non l'ho toccato. Prove: la fixture `blocco-schede` con due schede fra paragrafi spezzati, e un caso nella prova della riga di comando con un sottomodulo finto che non deve essere toccato. Esito 113 su 113, rispetto ai 109 di prima. Con la versione precedente cadono entrambi i casi nuovi.

**File:** `.claude/templates/md-unwrap/tools/md-unwrap.py`, `.claude/templates/md-unwrap/tests/run-tests.py`, `.claude/templates/md-unwrap/tests/fixtures/blocco-schede/input.md`, `.claude/templates/md-unwrap/tests/fixtures/blocco-schede/expected.md`.

**Template:** nessuna.

## 2026-12-23 - Immagini dentro la colonna in documento-stampa, riga d'avvio nei pre-commit

Due lezioni piccole di due progetti istanziati. L-131: in `documento-stampa.py` un'immagine più larga della colonna allargava la pagina. Il foglio ha ora `img { max-width: 100%; height: auto; }`, e l'autotest controlla che la regola stia nel foglio e nel documento prodotto, 10 prove su 10. La resa in un browser non l'ho verificata. L-027: un pre-commit che lavora in silenzio su un commit grande, come una fusione, sembra bloccato. Il modello di `readme-sync`, la sua istanza del template in `.githooks/pre-commit`, che resta identica al modello, e il gancio globale stampano ora su stderr una riga d'avvio con il numero di file in stage. Prova a mano su un repository di prova: la riga compare e il gancio esce 0. Quattro suite che toccano i ganci passano, 18 su 18. La cartella di quella prova a mano è nata con `mktemp` fuori dallo scratchpad ed è un residuo da togliere: `C:/Users/Utente/AppData/Local/Temp/tmp.Un5lHnuAob`.

**File:** `.claude/templates/documento-stampa/tools/documento-stampa.py`, `.claude/templates/readme-sync/githooks/pre-commit`, `.githooks/pre-commit`, `.claude/templates/gancio-globale/hooks/pre-commit`.

**Template:** nessuna.

## 2026-12-23 - lint-memoria spiega il caso della mezzanotte

Lezione L-099 di un progetto istanziato. Una sessione che passa la mezzanotte scrive le voci con la data del giorno prima e committa con quella nuova. `lint-memoria.py` segnalava allora un commit su codice senza voce, senza dire che il rimedio è una voce breve con la data dei commit che rimandi alla precedente, e non riscrivere le date delle voci. Ora, quando ci sono commit scoperti, stampa una riga `nota` con le loro date, quella dell'ultima voce e la data da usare. Il verdetto non cambia: il difetto resta un difetto. Prova aggiunta in `tests/test_lint_memoria.py`, con quattro casi su quattro; spegnendo la nota la prova nuova cade.

**File:** `.claude/templates/memoria-di-progetto/tools/lint-memoria.py`, `.claude/templates/tools/tests/test_lint_memoria.py`.

**Template:** nessuna.

## 2026-12-23 - Le consegne rifiutano i percorsi della postazione

Lezione L-137 di un progetto istanziato. `consegne-progetto.py` controllava i percorsi relativi dei file citati, ma accettava come testo libero titolo, sintesi e prossimi passi. Un percorso assoluto della postazione finiva così nel registro `.claude/memory/consegne`, che è tracciato, e il commit si fermava al controllo delle identità. Ora `deposita` e `incarica` fanno passare quei testi da `pubblicabile()`, che rifiuta con `percorso_della_postazione_nel_testo` un percorso con lettera di unità, una condivisione di rete o una cartella sotto `/home` o `/Users`; l'uscita è 2 e il registro resta vuoto. Il controllo sta alla scrittura e non alla lettura, così un registro scritto prima resta leggibile. La lezione proponeva di riusare `test-identita-personali.py`, ma quello lavora per impronte di un elenco privato e non riconosce la forma di un percorso; la forma è quella che usa anche `Test-Anonymization.py`. Prove della regola su nove testi, cinque da rifiutare e quattro da accettare (un indirizzo web, un'ora, due percorsi relativi, un rapporto). In `test_consegne.py` un caso nuovo prova tre campi: 25 su 25, più le 3 di `test-apertura-consegne.py`. Con la versione precedente il caso nuovo cade.

**File:** `.claude/templates/tools/consegne-progetto.py`, `.claude/templates/tools/test_consegne.py`.

**Template:** nessuna.

## 2026-12-23 - La passata ignora la vista Obsidian con qualunque nome

Lezione L-004 di un progetto istanziato. `_vault/` entrava nel `.gitignore` solo quando la creava `vault-progetto.py crea --ignora`, e né `gitignore.snippet` né la passata di allineamento la nominavano: una configurazione di Obsidian poteva finire versionata. La sezione 5c di `allinea-dal-template.py`, che dal 2026-12-22 aggiungeva `_notes/`, ora prova con `git check-ignore` tre percorsi di sonda e aggiunge in un solo esito le righe che mancano: `_notes/`, `_vault*/`, che copre sia `_vault` sia `_vault` seguito dal nome della radice, e `**/.obsidian/workspace*.json`. Non ho aggiunto `.obsidian/` in blocco né il controllo su un `.obsidian/` tracciato proposto dalla lezione, perché un progetto istanziato versiona di proposito la configurazione Obsidian del proprio vault di ricerca, per sue decisioni (ADR-035 e ADR-036), e lo stato personale, cioè i file workspace, è la sola parte che non va mai versionata. Le stesse righe sono in `gitignore.snippet`. Prove nella classe nuova `LivelloPrivatoIgnorato`: le righe vengono aggiunte, la configurazione di un vault versionato non diventa ignorata, una riga già presente non si ripete. La suite di allineamento passa 38 su 38; con la versione precedente la prima prova cade. Resta da decidere il nome di difetto della cartella, L-005, che è la metà di questa lezione: in tutto otto progetti hanno una vista, sei la chiamano `_vault` e due `_vault` seguito dal nome della radice.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_allinea_dal_template.py`, `.claude/templates/gitignore.snippet`.

**Template:** nessuna.

## 2026-12-23 - ricerca.py: collegamenti in cp1252 e avviso dell'elenco privato assente

Due lezioni di due progetti istanziati sullo stesso file di `analisi-codice`. L-113: i collegamenti `.url` della cartella sul Desktop si scrivevano con `Path.as_uri()`, che codifica i `%XX` in UTF-8, mentre Windows li legge con la codepage ANSI: una lettera accentata nel percorso diventava due caratteri e il collegamento non trovava il file, senza che niente lo segnalasse. La nuova `url_collegamento()` codifica in cp1252 e torna a UTF-8 solo per un percorso che cp1252 non sa scrivere. L'autotest prova un file `perché è così.html`: il collegamento, decodificato in cp1252, punta al file. Esito 11 su 11, e con la scrittura precedente quella prova cade. La seconda metà della lezione, cioè collegare anche le altre pagine HTML della cartella, non l'ho fatta. L-141: il controllo dei nomi riservati legge gli autori dei commit e l'elenco privato facoltativo `_notes/nomi-riservati.txt`, e senza l'elenco passava come se l'avesse letto. Ora `controlla` lo dice su stderr, con che cosa non ha guardato. L'avviso non ha una prova automatica: l'ho verificato leggendo il codice. Le correzioni piccole di stanotte che non riguardano `chiudi` sono passate dalla coda 05 a una coda nuova, `14-lezioni-piccole`, con un messaggio che le descrive.

**File:** `.claude/templates/analisi-codice/tools/ricerca.py`.

**Template:** nessuna.

## 2026-12-23 - Quattro controlli di chiusura del template rimessi in verde

Il giro di `chiudi -SoloControlli` sul template dopo le correzioni della notte ha dato quattro controlli caduti. Li ho letti uno per uno nel registro della corsa prima di correggere. Primo, `fix-missing-accents.py`: il README di `analisi-codice`, che ora punta a `COMPATIBILITA.md`, il nome vero del file, aveva un link la cui destinazione lo strumento voleva accentare, e accentarla avrebbe rotto il link. Il difetto era nello strumento: proteggeva indirizzi, percorsi con barre e code span, non la destinazione di un link Markdown senza barre. Ora protegge anche quella; un caso nuovo nell'autotest, 25 su 25, cade senza la protezione. Le due copie dello strumento, in `tools/` e in `fix-typography`, sono di nuovo identiche, e `test-tipografia.py` è verde. Secondo, `test-identita-personali.py`: la prova dell'autore preso dall'ambiente, scritta stanotte in `test_milestone_scope.py`, usava un indirizzo di esempio che non sta in `identita-forme-ammesse.txt`. L'ho sostituito con uno già ammesso invece di allargare l'elenco. Terzo, `lint-doc-references.py`: la riga 108 di `PROJECT-SYSTEM.md` nomina `tools/schede-narrative.txt` e `.claude/context`, che esistono nei progetti e non nel template; porta ora il marcatore `ref-assente`, come le altre righe di questo tipo. Quarto, `fonti-a-monte.py censisci --check`: `github:o/m` e `github:o/m1`, segnaposto delle prove di `installa-plugin.py`, erano presi per fonti. Li ho registrati con il comando `falso`, che prima verifica che a monte non esistano, e `fonti-a-monte.md` è stato rigenerato. Il censimento dice ora 340 fonti, tutte classificate e verificate.

**File:** `tools/fix-missing-accents.py`, `.claude/templates/fix-typography/tools/fix-missing-accents.py`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/PROJECT-SYSTEM.md`, `.claude/templates/fonti-a-monte.json`, `.claude/templates/fonti-a-monte.md`.

**Template:** nessuna.

## 2026-12-23 - Correzione: la protezione dei link in fix-missing-accents aveva un difetto mio

La voce precedente dichiara `fix-missing-accents.py` verde dopo la protezione delle destinazioni dei link. Era vero sul README di `analisi-codice`, l'unico file che avevo riprovato. La corsa successiva dei controlli di chiusura ha però trovato due file di `academic-researcher/`, mai toccati, da modificare senza nessuna forma accentata. La causa: in una riga dove un indirizzo è protetto prima e poi una parentesi chiusa più avanti chiude la destinazione del link, il segnaposto dell'indirizzo finiva dentro il testo protetto dal link, e il ripristino in un solo passaggio non scendeva al livello interno. Ora il ripristino si ripete finché restano segnaposti, e il segnaposto usa un carattere di uso privato invece delle cifre, che il pattern dei percorsi poteva leggere come parte di un percorso. Due casi nuovi nell'autotest, 27 su 27; senza il ripetere quello annidato cade. Il primo caso che avevo scritto non annidava e passava anche senza la correzione: l'ho riscritto con la forma della riga reale. Sull'intero template: 510 file esaminati, 0 da modificare; le due copie dello strumento sono identiche e `test-tipografia.py` è verde.

**File:** `tools/fix-missing-accents.py`, `.claude/templates/fix-typography/tools/fix-missing-accents.py`.

**Template:** nessuna.

## 2026-12-23 - verifica-ripresa segnala un file di ripresa più vecchio del work-log

Lezione L-026 di un progetto istanziato. Lì il file di ripresa era rimasto fermo sei giorni, con tre rilasci, quattro richieste di unione fuse e decine di voci di work-log. `verifica-ripresa.py` confronta commit e albero con l'impronta, non il contenuto del file con lo stato, quindi la sessione dopo lo avrebbe letto come presente. Ora `confronta` legge la data più recente delle voci `## AAAA-MM-GG` del work-log e la data dell'ultima scrittura del file di ripresa, che non è tracciato. Quando il work-log è più avanti lo dichiara come divergenza. Il confronto è per giorno, quindi lo stesso giorno non diverge mai. Due prove nell'autotest, una che non diverge e una che diverge: 44 su 44, e con il controllo spento la seconda cade. Prova sui progetti veri: due progetti istanziati non divergono, il template sì. Nel template il file di ripresa era fermo al 22 mentre stanotte il work-log ha voci del 23, ed era una divergenza vera: ho aggiunto in testa una sezione sulla notte e lasciato sotto, intatta, la sezione di un'altra sessione. Non ho fatto l'altra metà della lezione, cioè impedire a `chiudi` di registrare l'impronta finché il file non è stato riscritto.

**File:** `.claude/templates/tools/verifica-ripresa.py`.

**Template:** nessuna.

## 2026-12-23 - check-eol avvisa di una codifica persa nelle righe nuove

Lezione L-069 di un progetto istanziato. In un albero condiviso un secondo agente aveva scritto sedici righe con il punto interrogativo letterale al posto delle lettere accentate, e a video sembrava un difetto di visualizzazione. Prima di scrivere il controllo ho misurato il carattere di sostituzione U+FFFD nei file tracciati di tutti i repository della macchina. Zero nel template e in tre progetti; presente in cinque progetti, in dati presi da fonti esterne e in codice che gestisce la decodifica, fino a 284 righe in un file. Un controllo su tutto l'albero li avrebbe fermati a torto. `check-eol.py` guarda quindi soltanto le righe aggiunte rispetto a HEAD e i file nuovi non ignorati, e stampa un avviso senza cambiare l'esito. Cerca U+FFFD in ogni file e, nei soli `.md`, un punto interrogativo fra due lettere, in una riga che non contenga un indirizzo né codice fra apici inversi. Una domanda scritta in prosa, cioè una lettera seguita da un punto interrogativo e da uno spazio, non scatta, e per la stessa ragione non scatta una lettera accentata persa in fine di parola: è il limite dichiarato di questa forma. La console di Windows non sapeva stampare U+FFFD, e ora lo strumento sostituisce i caratteri che non sa scrivere. Prova in `tests/test_check_eol_ps1.py`: una riga vecchia con U+FFFD non avvisa, due righe nuove sì, un indirizzo con parametri e una domanda no. Con la ricerca di U+FFFD spenta la prova cade. Sul template e su due progetti istanziati l'avviso oggi non compare.

**File:** `.claude/templates/tools/check-eol.py`, `.claude/templates/tools/tests/test_check_eol_ps1.py`.

**Template:** nessuna.

## 2026-12-23 - chiudi dichiara i controlli che salta perché lo strumento manca

Lezione L-026 di un progetto istanziato. `chiudi` cerca lo strumento di ogni controllo nelle cartelle del progetto e saltava in silenzio quelli che non trovava. In quel progetto `check-eol.py` e `lint-doc-references.py` stavano solo nella copia dei modelli e non sono mai girati, mentre una regola dichiara `check-eol` il presidio automatico di ogni chiusura. Misurati a mano dal progetto, avrebbero trovato due file misti, quattro caratteri di controllo e 59 riferimenti rotti. Ora `chiudi-sessione.ps1` e `chiudi-sessione.sh` raccolgono i controlli saltati per questa ragione e li stampano in una riga dopo i controlli, senza cambiare l'esito. Non ho fatto le altre due proposte della lezione. La prima è cercare gli strumenti anche in `.claude/templates/tools/`: accenderebbe di colpo controlli bloccanti in tutti i progetti, quindi la lascio come decisione del proprietario. La seconda è far percorrere a `check-eol` i file tracciati invece del disco. Prove in `tests/test_milestone_scope.py`, una per variante: un repository senza strumenti vede la riga con `check-eol.py`. La variante bash gira fuori da Windows, dove `bash` è quello di WSL e non legge un percorso Windows; l'ho provata in WSL. Con le versioni precedenti cadono entrambe. Suite di `chiudi`: 29 su 29 su Windows e 31 su 31 su Linux, con le saltate di piattaforma; l'autotest dello script PowerShell è verde e lo script resta in solo ASCII. Un mio errore nel giro, senza danno: il heredoc di Bash si è chiuso sulla parola EOF contenuta nel testo da sostituire, Python non è partito e i file sono rimasti identici, verificato con `cmp` prima di rilanciare.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_milestone_scope.py`.

**Template:** nessuna.

## 2026-12-23 - La riga dei controlli saltati, letta sul template, e lint-memoria con le due forme del campo

La corsa 12 di `chiudi -SoloControlli` sul template è verde. La riga nuova dei controlli saltati dice che nel template stesso tre strumenti non sono mai girati: `lint-memoria.py`, `Test-Anonymization.py` e `doc-ingest.py`. Stanno nelle cartelle dei rispettivi pacchetti, che `chiudi` non percorre. Misurati a mano: `Test-Anonymization.py` dà 8 riscontri bloccanti e 25 da valutare a mano, già fra le decisioni del mattino. `lint-memoria.py` dava 0 difetti e 68 avvisi, cioè una voce senza elenco dei file per ciascuna voce del work-log. La causa: il template scrive quel campo come `**File:**` (66 voci su 68), mentre lo strumento riconosceva solo la forma dei progetti, «File toccati». Ora le accetta entrambe, e sul template restano 2 avvisi veri, due voci del 16 e del 18 dicembre senza nessuna delle due forme. Prova in `tests/test_lint_memoria.py`, cinque casi su cinque; accettando una sola forma la prova cade. Se far trovare a `chiudi` anche gli strumenti dei pacchetti resta la decisione già annotata.

**File:** `.claude/templates/memoria-di-progetto/tools/lint-memoria.py`, `.claude/templates/tools/tests/test_lint_memoria.py`.

**Template:** nessuna.

## 2026-12-23 - chiudi dichiara i passi Python della CI che non esegue

Lezione L-055 di un progetto istanziato. Lì la CI di una richiesta di unione è diventata rossa su un controllo di allineamento che `chiudi -SoloControlli` non eseguiva, e il difetto si è visto un giro intero più tardi, dopo il push. Il meccanismo per dichiarare quei passi esiste dall'11 novembre, `tools/controlli-progetto.txt`, ma nessuno si accorge quando un passo nuovo entra nella CI e non nell'elenco. Ora le due varianti di `chiudi` leggono i workflow in `.github/workflows`, raccolgono i passi `python tools/<nome>.py` e `python scripts/<nome>.py` e stampano, senza fermare, quelli che non stanno né fra i controlli propri di `chiudi` né in `tools/controlli-progetto.txt`. Prove in `tests/test_milestone_scope.py`, una per variante, con un passo solo nella CI e uno dichiarato: compare il primo e non il secondo. Con le versioni precedenti cadono entrambe. Suite di `chiudi`: 30 su 30 su Windows e 32 su 32 su Linux, con le saltate di piattaforma; l'autotest dello script PowerShell è verde. Misura a mano sul progetto della lezione, senza lanciarvi `chiudi`: la riga oggi nominerebbe due passi, entrambi plausibilmente legati alla CI per natura, uno dei quali verifica un indirizzo di anteprima. È un avviso, quindi resta a quel progetto dichiararli o lasciarli dove sono.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_milestone_scope.py`.

**Template:** nessuna.

## 2026-12-23 - Il riepilogo dei pacchetti e il gate dovuto entrano all'apertura di ogni progetto

Lezioni L-001 e L-101 di due progetti istanziati. Il riepilogo dei pacchetti e la riga «Gate dovuto» entravano in contesto solo quando la sessione passava da `/riprendi`, e una sessione aperta con una richiesta diretta non li vedeva. Un progetto aveva rimediato con un proprio script di apertura, che nessun altro aveva. Ora `verifica-pacchetti.py` ha il modo `--hook`, che stampa il riepilogo e, quando il gate è dovuto, aggiunge l'istruzione all'agente di dirlo nella prima risposta e di avviare `gate-pacchetti` dopo il recap. Esce sempre con zero, e se il riepilogo non si calcola lo dice invece di fermare l'apertura. Senza argomenti ricava la radice dalla propria posizione, perché la cartella da cui parte un aggancio non è garantita. `hook-progetto.json` lo dichiara all'avvio, così l'allineamento lo fonde nel `.claude/settings.json` di ogni progetto che ha lo strumento, e la parità lo porta in Codex. Prova in `tests/test_gate_dovuto.py`: con il gate dovuto la riga e l'istruzione compaiono, dopo una tornata registrata l'istruzione sparisce, e l'uscita è zero in entrambi i casi. Con la versione precedente la prova cade. Le suite del gate e degli agganci di progetto passano, 18 su 18; la parità con Codex è allineata, con 27 funzionalità, 94 strumenti e 0 problemi. Nei progetti che stampano già il gate da uno script proprio la riga comparirà due volte, finché quello script non la toglie.

**File:** `.claude/templates/tools/verifica-pacchetti.py`, `.claude/templates/hook-progetto.json`, `.claude/templates/tools/tests/test_gate_dovuto.py`.

**Template:** nessuna.

## 2026-12-23 - dove-usato avvisa quando un termine è anche una parola comune

Lezione L-132 di un progetto istanziato. Un nome di funzione che coincide con una parola della lingua del progetto trovava ogni testo e ogni traduzione che la usava: 168 occorrenze, in maggioranza prosa, contro le decine dei simboli vicini. Ora `dove-usato.py` segnala un termine quando ha almeno dieci occorrenze e più della metà sta nel livello etichetta, cioè nelle traduzioni. L'avviso compare nel riepilogo della mappa, con il rimedio adottato in quel progetto, e accanto al conteggio su stderr. La soglia di dieci evita l'avviso su un termine raro. Prova nuova in `tests/test_dove_usato.py`: due termini, solo quello che sta soprattutto in traduzione riceve l'avviso, e sotto le dieci occorrenze l'avviso non scatta. Con la versione precedente la prova cade. Un mio errore nel giro, nella prova e non nello strumento: prendevo il testo dopo il riepilogo invece del riepilogo. Le prove di `analisi-codice/tests/` non hanno un esecutore, quindi la prova sta nella suite degli strumenti.

**File:** `.claude/templates/analisi-codice/tools/dove-usato.py`, `.claude/templates/tools/tests/test_dove_usato.py`.

**Template:** nessuna.

## 2026-12-23 - La riscrittura della storia rimappa anche gli hash citati nei testi

Lezione L-163 di un progetto istanziato. Una bonifica con git-filter-repo che conserva l'albero finale cambia comunque l'hash di ogni commit. `riscrittura-storia.py` rimappava solo le ancore delle schede, il commit di riferimento dell'indice e l'impronta di ripresa; le citazioni fra apici inversi, i link fissati a un commit e gli hash nei registri restavano quelli di prima. In quel progetto le citazioni sono state riportate a mano, più di mille. Ora `rimappa_citazioni` percorre i file di testo tracciati, cioè Markdown, testo, JSON, YAML, HTML, CSV e LaTeX. Ogni gettone esadecimale da 7 a 40 caratteri prefisso di un solo commit della mappa, diventa il prefisso nuovo della stessa lunghezza, allungato se nella storia nuova è ambiguo. I prefissi ambigui nella storia vecchia restano e si contano. Lo usano sia `pubblica`, che include i file cambiati nel commit delle ancore, sia il comando `ancore`. L'autotest ha ora un file con una citazione breve, un link a un commit intero e un numero di sole cifre; dopo la pubblicazione i primi due sono rimappati e il terzo è intatto. Togliendo la rimappatura l'autotest cade sulla citazione rimasta vecchia. Serve alle due riscritture della storia già pianificate dal proprietario in due progetti istanziati.

**File:** `.claude/templates/tools/riscrittura-storia.py`, `.claude/templates/tools/README.md`.

**Template:** nessuna.

## 2026-12-23 - chiudi dichiara i file di prova del progetto che non lancia

Lezione L-098 di un progetto istanziato. Lì un test che sorvegliava un'invariante fra più lettori dello stesso file è diventato rosso, e nessuno l'ha visto perché la chiusura non lo eseguiva: i commit sono passati verdi e uno strumento ha smesso di partire. Ora le due varianti di `chiudi` elencano i file di prova tracciati del progetto che non stanno fra i controlli eseguiti, al più sei nomi più il conteggio del resto, in una riga che non cambia l'esito. I percorsi guardati sono `tests/test*.py`, `tools/test-*.py`, `tools/test_*.py`, `tools/tests/test*.py` e `scripts/test*.py`; il confronto con i controlli dichiarati è sul solo nome del file. Misurato con `git ls-files` su cinque progetti istanziati: in quello della lezione ci sono 17 file di prova e uno solo è dichiarato, quindi la riga ne nominerà 16. Gli altri quattro progetti ne hanno da 1 a 2. Prove in `tests/test_milestone_scope.py`, una per variante, con un file di prova non dichiarato e uno dichiarato: compare il primo e non il secondo. Con le versioni precedenti cadono entrambe. Suite di `chiudi`: 31 su 31 su Windows e 33 su 33 su Linux, con le saltate di piattaforma; l'autotest dello script PowerShell è verde, fine riga e solo ASCII conservati.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/tests/test_milestone_scope.py`.

**Template:** nessuna.

## 2026-12-23 - Corsa 14 dei controlli, un segnaposto preso per fonte, e due lezioni nella norma degli alberi di lavoro

La corsa 14 di `chiudi -SoloControlli` sul template si è fermata sul censimento delle fonti a monte. Il link d'esempio dell'autotest di `riscrittura-storia.py`, un indirizzo GitHub con proprietario e nome di una lettera, è stato preso per un repository da cui il template prende codice. Errore mio, lo stesso di ieri sera con i segnaposto di `installa-plugin`. È registrato fra i falsi e il documento delle fonti è rigenerato: 340 fonti, tutte classificate e verificate. Nella norma `skills/alberi-di-lavoro/RIFERIMENTO.md` entrano due lezioni di un progetto istanziato. L-124: ogni albero ha una `node_modules` propria, e prima di un `npm ci` si controlla con `test -L` che non sia un collegamento, perché `npm ci` svuota la cartella seguendo il collegamento; la causa nel caso osservato è probabile e non provata, ed è scritto così. L-068: per confrontare un file con la versione committata si legge `git show HEAD:percorso`, non si usa `git stash`, che cambia l'indice. La copia Codex della skill rimanda allo stesso riferimento e la parità resta allineata. Anche L-032 di un altro progetto è coperta a metà dalla rimappatura delle citazioni; resta la metà su `verifica-ripresa`.

**File:** `.claude/templates/fonti-a-monte.json`, `.claude/templates/fonti-a-monte.md`, `.claude/skills/alberi-di-lavoro/RIFERIMENTO.md`.

**Template:** nessuna.

## 2026-12-23 - verifica-schede conta le schede da rileggere anche sull'albero di lavoro

Lezione L-089 di un progetto istanziato. Prima dei commit di un lavoro lungo `verifica-schede.py` dava 10 schede superate, perché confronta l'ancora con HEAD; contate sull'albero di lavoro erano 46. Ora l'opzione `--albero` confronta l'ancora con i file su disco, compresi i nuovi non tracciati, e la riga del rapporto dice che il conteggio è fatto così. Il comportamento senza opzione non cambia. Due casi nel self-test, con un repository di prova: un file cambiato e uno nuovo superano l'ancora con `--albero` e non contro HEAD. Self-test 51 su 51, e con il confronto che ignora l'opzione il caso nuovo cade; `tests/test_verifica_schede.py` 14 su 14. Misurato in un progetto istanziato con l'albero già pulito sui percorsi coperti: 9 schede superate in entrambi i modi, come atteso. La skill `sync-context` rimanda all'opzione nel paragrafo della prima cecità; Codex legge la stessa skill per rimando, quindi vale per entrambi i client.

**File:** `.claude/templates/tools/verifica-schede.py`, `.claude/skills/sync-context/SKILL.md`.

**Template:** nessuna.

## 2026-12-23 - La riscrittura della storia prova build e test sulla punta riscritta, e una correzione alla rimappatura delle citazioni

Lezione L-094 di un progetto istanziato. Lì la riscrittura ha sostituito un nome con un segnaposto anche nel codice: due sorgenti non compilavano più, due prove cercavano una sottostringa sparita, e la storia è stata pubblicata così. Ora `riscrittura-storia.py prepara` accetta `--prova` con un comando di build e prove. Lo esegue su un clone della punta riscritta, che poi toglie, e si ferma con le ultime righe dell'uscita se il comando fallisce. Quando la punta cambia di proposito, con `--consenti-punta`, il comando è obbligatorio. Tre casi nell'autotest: senza `--prova` la preparazione si ferma, con un comando che esce con 4 si ferma, con un comando che controlla la sostituzione va avanti e non lascia il clone. Rendendo la prova inerte l'autotest cade. Non fatta la parte documentale della lezione in `BONIFICA-STORIA.md`: segnaposto che siano identificatori validi, sottostringhe cercate anche in minuscolo.

Correzione a una mia scrittura di stanotte. La rimappatura delle citazioni scartava i gettoni di sole cifre, ma un hash abbreviato di sette caratteri è fatto di sole cifre circa una volta su ventisette. L'autotest è caduto proprio così, con una citazione rimasta vecchia. Il filtro è tolto: decide la corrispondenza con un solo commit della mappa, e che un numero qualunque sia prefisso di un commit è trascurabile. L'autotest è passato tre volte di fila, con hash diversi a ogni corsa. La voce precedente del work-log è corretta di conseguenza.

**File:** `.claude/templates/tools/riscrittura-storia.py`, `.claude/templates/tools/README.md`.

**Template:** nessuna.

## 2026-12-23 - Settantuno lezioni documentali portate nei riferimenti delle skill, con quattro agenti

Incrociando il triage delle lezioni con l'elenco di quelle già portate, ne restavano 163 da attuare, e 71 avevano come destinazione cinque file di riferimento caricati su richiesta, non regole sempre attive: `skills/prove-che-misurano/RIFERIMENTO.md` 38, `skills/pipeline-app/RIFERIMENTO.md` 13, `skills/progetti-su-vm/RIFERIMENTO.md` e `skills/separazione-ambienti/RIFERIMENTO.md` 11, `docs/filone-sviluppo-google.md` 9. Le ho date a un workflow di quattro agenti, uno per file, con il testo completo di ogni lezione e il mandato di aggiungere soltanto, senza nomi di progetto né valori reali, e di dichiarare le lezioni già coperte o non generali. Tutte e 71 risultano inserite, nessuna dichiarata già coperta. Verificato da me: 172 righe aggiunte e nessuna tolta; nessuna delle 53 voci di identità nei file propagati; nessun trattino lungo né grassetto; md-unwrap e i correttori degli accenti puliti secondo gli agenti. Il campione che ho letto è generale e porta caso e rimando. `lint-prosa` dà 8 segnalazioni statistiche sui cinque file, non bloccanti. Il fatto che nessuna lezione sia risultata già coperta non l'ho verificato voce per voce: se una ripete un paragrafo esistente, lo si vedrà rileggendo il diff prima del commit. Le registrazioni nell'elenco delle lezioni recepite portano la nota che il testo è scritto da un agente e riletto per campione. Delle altre 92, due le ho portate io nello stesso giro (L-089 e L-094 di un progetto istanziato); le 90 restanti aspettano, in gran parte perché toccano regole sempre attive, che pesano su ogni sessione e chiedono una scelta del proprietario, oppure codice.

**File:** `.claude/skills/prove-che-misurano/RIFERIMENTO.md`, `.claude/skills/pipeline-app/RIFERIMENTO.md`, `.claude/skills/progetti-su-vm/RIFERIMENTO.md`, `.claude/skills/separazione-ambienti/RIFERIMENTO.md`, `docs/filone-sviluppo-google.md`.

**Template:** nessuna.

## 2026-12-23 - Un documento dichiara se le sue sezioni si aprono aperte

Lezione L-116 di un progetto istanziato. `documento-genera.py` è nato per le analisi del codice e apriva sempre le sezioni chiuse; usato per un report destinato alla direzione ha prodotto un documento da aprire sezione per sezione, la forma sbagliata. Ora il frontmatter accetta `sezioni: aperte` o `sezioni: chiuse`, con chiuse come predefinito, e un valore diverso ferma la generazione. La pagina lo porta come attributo del `body` e lo script delle pieghe non chiude le sezioni dichiarate aperte. `documento-estrai.py` rimette il campo nel frontmatter, altrimenti il giro chiuso non chiuderebbe. Tre prove nuove nell'autotest: la pagina dichiara la forma e il giro la conserva, senza dichiarazione non c'è l'attributo, lo script controlla l'attributo. Autotest 41 su 41; con l'estrattore di prima la prova del giro cade. L'intestazione dello strumento descrive il campo.

**File:** `.claude/templates/analisi-codice/tools/documento-genera.py`, `.claude/templates/analisi-codice/tools/documento-estrai.py`.

**Template:** nessuna.

## 2026-12-23 - Una prova che cade se il wipe torna ad aspettare un ingresso aperto

Lezione L-072 di un progetto istanziato. In Windows PowerShell 5.1 un limite di attesa su `[Console]::In` non scatta, perché il lettore è sincronizzato. `chiudi -SoloControlli` lanciato da Bash era rimasto fermo oltre venti minuti. La correzione era nel template dal 3 dicembre: `session-end-wipe.ps1` legge dallo stream grezzo e si arrende dopo due secondi. Mancava la prova che cadesse se il difetto tornava. `tests/test_wipe_ingresso_aperto.py` lancia il wipe con `-DryRun`, con radici finte per account, temporanei, cache e quarantena, e con un ingresso rediretto che non si chiude mai. La prova passa in 2,3 secondi. Con la lettura di prima su `[Console]::In` cade al tetto di 45 secondi, e il processo viene fermato per albero. Il file è stato ripristinato e confrontato byte per byte.

**File:** `.claude/templates/tools/tests/test_wipe_ingresso_aperto.py`.

**Template:** nessuna.

## 2026-12-23 - check-visibilita censisce tutti i repository di un account

Lezione L-025 di un progetto istanziato. `check-visibilita.py` confrontava dichiarato e osservato solo nei progetti che lo istanziano. Un repository di utilità personale, non istanziato, con gli script di backup della macchina, era pubblico senza che nessun controllo lo notasse. Ora `--account <owner>`, ripetibile, con `--cartelle` elenca con `gh repo list` i repository di ogni account, legge le dichiarazioni dai cloni locali nelle cartelle date e segnala i pubblici che nessun clone dichiara tali. Fallisce solo quando un pubblico è dichiarato privato o interno dal proprio clone. Se `gh` è autenticato con un utente diverso dal proprietario, lo dice: in quel caso vede soltanto i pubblici e il conteggio dei privati non è una misura. Due casi nell'autotest: classificazione in dichiarati, ignoti e contrari, e lettura delle dichiarazioni da un clone con lo slug portato in minuscolo. Autotest 11 su 11; con la classificazione che confonde ignoti e dichiarati cade. Misura sull'account personale del proprietario, con le due unità dei progetti: 34 repository visibili, tutti pubblici, con `gh` autenticato come un altro utente, quindi i privati non si vedono. Solo 2 dei 34 sono dichiarati pubblici da un clone con la riga `<!-- visibilita: ... -->`, 32 no. Fra questi c'è anche un progetto che nel `CLAUDE.md` dichiara la visibilità in prosa e non nella forma che lo strumento legge. La lacuna vera è quindi la riga di dichiarazione mancante, ed è una decisione del mattino.

**File:** `.claude/templates/tools/check-visibilita.py`.

**Template:** nessuna.

## 2026-12-23 - Secondo lotto: ventisei lezioni in norme, README di pacchetto e skill, e una correzione al registro del primo

Ricostruito l'elenco delle lezioni restanti, 39 avevano come destinazione un documento non caricato all'avvio: norme, README e guide di pacchetto, riferimenti e corpo di skill. Ne ho escluse 12. Le 9 del filone Google erano già portate: risultavano aperte perché l'agente del primo lotto aveva restituito il nome del progetto anonimizzato, e la registrazione non combaciava. Altre 3 andavano in due file con modifiche non mie in corso o nel catalogo dei pacchetti, che decide il gate. Le 27 restanti sono andate a due agenti su insiemi di file disgiunti, con il mandato di prima. In più dovevano seguire la forma delle voci nelle norme, non toccare il frontmatter delle skill e copiare il nome del progetto nella risposta così com'è. Esito: 26 inserite e 1 scartata con un motivo che condivido. Le skill di conformità del pacchetto `grc-skills` sono copie verbatim di un progetto a monte, che l'aggiornamento mensile riscriverebbe; quel controllo va scritto in un documento proprio del template. Verificato da me: 46 righe aggiunte; nessuna voce di identità nei file propagati; nessun trattino lungo, segno meno, accento scritto con l'apostrofo o acuto sbagliato nelle righe nuove; il campione letto è generale. Due correttori tipografici saltano i file sotto `.claude/templates/`, quindi su quei file il controllo è stato fatto con uno script sulle sole righe aggiunte. Corretto anche il registro del primo lotto: le 9 lezioni del filone Google portano ora il nome vero del progetto. Le quattro registrazioni del primo lotto coincidono una per una con i file dei lotti.

**File:** diciotto documenti fra `.claude/norme/`, `.claude/skills/` e `.claude/templates/`, elencati nella coda 14 dei commit.

**Template:** nessuna.

## 2026-12-23 - Una prova misurava dove pytest mette le cartelle temporanee

Nella suite completa su WSL è caduta `test_registry_entries_in_temp_folders_are_not_counted`, scritta in questo stesso ciclo di lavoro. La prova dava per scontato che `tmp_path` stesse sotto la radice temporanea del sistema. Lanciata con `--basetemp` sotto la home, come faccio per non lasciare residui in `/tmp`, la cartella non era più temporanea e il risultato cambiava. Il difetto stava nella prova, non nello strumento: ora crea la propria cartella con `tempfile.mkdtemp()` e la toglie alla fine. Risultati: su WSL 17 passate e 6 saltate, su Windows 23 passate. Suite complete prima della correzione: su Windows 267 passate e 12 saltate; su WSL 262 passate, 16 saltate e questa sola caduta.

**File:** `.claude/templates/tools/tests/test_session_alignment.py`.

**Template:** nessuna.

## 2026-12-23 - Revisione dei sei file di codice rimasti senza: un rilievo, corretto

Revisione di livello alto con `/code-review` su `guida-grafica.py`, `installa-plugin.py`, `nuovi-strumenti.py`, `passata-in-sospeso.py`, `test-parita.py` e `prove-strumenti.yml`, i file di codice che il registro dava senza revisione. Un rilievo importante, confermato leggendo il codice. In `passata-in-sospeso.py` il caso della passata applicata con progetti `parziale` restituiva 1, e `main()` legge ogni codice diverso da zero come «da misurare». Con `--misura` ogni apertura avrebbe quindi lanciato in sottofondo una passata di decine di minuti finché il conflitto restava aperto, e quella passata riscriveva il registro consigliando `-Applica` invece della risoluzione a mano. Ora quel caso ha un codice proprio e `serve_misura()` decide quando misurare. Il codice di uscita del programma resta 1, quindi `chiudi` lo mostra come prima. Prova nuova in `test_session_alignment.py`, 23 su 23; con il codice di prima cade. Gli altri cinque file non hanno rilievi.

**File:** `.claude/templates/tools/passata-in-sospeso.py`, `.claude/templates/tools/tests/test_session_alignment.py`.

**Template:** nessuna.

## 2026-12-23 - Revisione di dodici prove e di un file Codex: tre testi promettevano il contrario del codice

`/code-review` di livello alto sulle 12 prove e su `openai.yaml` della skill `riprendi`, che il registro dava senza revisione. Un rilievo importante, confermato. Per decisione del proprietario del 2026-12-22, il passo 8c di `allinea-dal-template.py` riaccende i plugin del filone qualità anche dove il progetto li aveva spenti. Resta spento solo un plugin rifiutato al gate dopo quella data, e la prova lo verifica. Tre testi dicevano invece che un plugin messo a false dal progetto resta spento: il commento del passo, la docstring e il nome della prova, e la regola `revisione-del-codice.md`, caricata a ogni sessione. Allineati tutti al codice; la regola ora nomina anche il solo modo di tenere un plugin spento, cioè il rifiuto al gate registrato in `.claude/pacchetti.json`. Ho conservato il fine riga CRLF della copia di lavoro della prova. La prova passa 4 su 4. La regola rispetta la convenzione Markdown, il conteggio delle istruzioni resta sotto le soglie, con il progetto a 81.365 caratteri su 100.000, e la verifica di identità è pulita. Le altre undici prove e `openai.yaml` non hanno rilievi.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_plugin_progetto.py`, `.claude/rules/revisione-del-codice.md`.

**Template:** nessuna.

## 2026-12-23 - Revisione completa di allinea-dal-template.py: sette rilievi, tutti corretti

La revisione della coda 01 era aperta, e l'avevo registrata per errore come fatta quando avevo toccato soltanto un commento del file. `/code-review` di livello alto sull'intero strumento ha trovato sette rilievi importanti; li ho verificati uno per uno nel codice e li ho corretti tutti, ciascuno con una prova che cade sul codice di prima.

Tre riguardano il passo 8c dei plugin. Un rifiuto al gate successivo al 2026-12-22 non spegneva un plugin già acceso da una passata precedente, mentre il blocco Codex lo scriveva spento, quindi i due client divergevano: ora lo spegne. Un rifiuto senza data, o con la data in un'altra forma, veniva superato come se fosse anteriore alla decisione: ora si rispetta, tramite `rifiuto_anteriore()`. Il registro `.claude/pacchetti.json` diventava «adottato» anche quando `settings.json` era illeggibile e il plugin non era stato acceso: ora resta com'era.

`segna_consegna` rimisurava alla seconda corsa i file della prima. Così un file ritoccato dal progetto fra le due corse tornava ad apparire come consegna della passata, e `chiudi` del progetto si fermava sul suo stesso lavoro. Ora si rimisurano solo i file di questa corsa; dentro una cartella generata un file già misurato conserva l'impronta. Resta un limite dichiarato: un file nuovo che il progetto crea sotto `.agents/skills/` fra due corse viene ancora attribuito alla passata.

Un hook uguale al template ma estratto con CRLF risultava UGUALE e non veniva mai riscritto: ora torna LF. `.gitignore` e `.gitattributes` non UTF-8, come quelli che PowerShell 5 scrive in UTF-16, venivano decodificati con sostituzione e riscritti illeggibili; ora restano intatti e la riga si chiede a mano con un CONFLITTO, e il BOM UTF-8 si conserva.

Infine `chiudi-allineamento.ps1` mette in stage gli hook di primo livello con il bit di esecuzione: da Windows il file non lo porta, e un clone POSIX con `core.hooksPath=.githooks` li ignorerebbe. Prove nuove: tre in `test_plugin_progetto.py`, una nel nuovo `test_segna_consegna.py`, tre in `test_hook_git_progetto.py` e un caso nell'autotest di `chiudi-allineamento`, 44 su 44. Suite dell'allineamento e della chiusura: su Windows 125 passate e 5 saltate, su WSL 115 passate e 15 saltate.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/chiudi-allineamento.ps1`, `.claude/templates/tools/tests/test_plugin_progetto.py`, `.claude/templates/tools/tests/test_segna_consegna.py`, `.claude/templates/tools/tests/test_hook_git_progetto.py`.

**Template:** nessuna.

## 2026-12-23 - Revisione dei file registrati senza averla avuta: tre rilievi, corretti

Correzione di un errore mio. Al passo precedente avevo registrato come revisionati `chiudi-allineamento.ps1` e le prove nuove, ma la revisione non li aveva visti. `/code-review` di livello alto li ha rivisti, insieme a `check-visibilita.py`, `documento-genera.py` e `documento-estrai.py`, che finora avevo rivisto solo a mano. Ne sono usciti tre rilievi importanti, tutti confermati.

Il bit eseguibile introdotto stanotte in `chiudi-allineamento.ps1` falliva su un hook di primo livello rimosso o spostato dalla passata. `update-index` su un percorso assente esce con errore e lascia l'indice pieno: da lì ogni giro successivo si sarebbe fermato su «stage preesistente». Ora prende solo gli hook che esistono ancora, ed è coperto da un caso nell'autotest; con il codice di prima il caso cade.

Il filtro delle corse vecchie valeva solo per `allineato`. Un `parziale` di una corsa ormai cancellata ricompariva a ogni giro come «rapporto mancante»; ora vale anche per `parziale`. Il filtro sta nel corpo dello script, che l'autotest non esercita, quindi questa correzione non ha una prova.

`sezioni: chiuse`, dichiarato esplicitamente, generava una pagina valida ma non chiudeva il giro, perché l'estrattore rimetteva nel frontmatter solo `aperte`. Ora la pagina porta il valore dichiarato e l'estrattore lo rimette. L'intestazione dello strumento dice in che posizione va il campo, perché il giro confronta il testo. Prova nuova: con l'estrattore di prima cade. Autotest: `chiudi-allineamento` 45 su 45, `documento-genera` 42 su 42.

Lezione registrata in un progetto istanziato come L-035: la registrazione di una revisione certifica il file com'è in quel momento, quindi registrare dopo aver corretto certifica anche correzioni che nessuno ha rivisto. Per questo anche queste tre correzioni passano da una nuova `/code-review` prima di essere registrate.

**File:** `.claude/templates/tools/chiudi-allineamento.ps1`, `.claude/templates/analisi-codice/tools/documento-genera.py`, `.claude/templates/analisi-codice/tools/documento-estrai.py`.

**Template:** nessuna.

## 2026-12-23 - Quarta revisione dell'allineamento: quattro rilievi, due sulle correzioni di stanotte

Rivedendo le correzioni prima di registrarle, come chiede L-035, `/code-review` ha trovato quattro rilievi importanti, tutti confermati e corretti.

Due riguardavano la mia correzione delle impronte. Il salto che conservava l'impronta vecchia dentro una cartella generata faceva passare per lavoro del progetto un adattatore che la seconda corsa aveva appena rigenerato, e `chiudi` della sessione lo avrebbe committato. Ora le cartelle generate si rimisurano a ogni corsa, e il dubbio va a bloccare, non a committare. Il secondo: un marcatore scritto prima delle impronte, esteso da una corsa nuova, perdeva i propri file, perché in `verifica-milestone.py` un file senza impronta usciva dal perimetro. Ora un file elencato per nome senza impronta resta in sospeso, mentre uno nato sotto una cartella generata resta del progetto.

`Come-Template` in `chiudi-allineamento.ps1` confrontava solo con la testa attuale del template. Se il template andava avanti dopo la corsa, un file riportato a mano alla versione della corsa restava fuori dal commit dell'allineamento. Ora accetta anche il commit della corsa preso dal registro, ed è coperto da due casi nell'autotest, con e senza quel commit.

Infine, un `AGENTS.md` risolto a mano tornava in conflitto a ogni passata dopo che il passo 8e vi aggiungeva il blocco del template. Ora la risoluzione vale anche con la firma calcolata senza il blocco. La firma registrata resta quella del contenuto intero, perché `verifica-milestone` la ricalcola al commit: cambiarla avrebbe rotto quel controllo, e me ne sono accorto prima di finire. Resta un limite dichiarato nel codice: se il file risolto aveva già il blocco e il template lo cambia, il conflitto si riapre. Prove: tre nuove in `test_segna_consegna.py`, ciascuna verificata con il codice di prima; autotest di `chiudi-allineamento` 47 su 47.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/chiudi-allineamento.ps1`, `.claude/templates/tools/tests/test_segna_consegna.py`.

**Template:** nessuna.

## 2026-12-23 - Quinta revisione: otto rilievi, sette corretti e uno rimandato

La revisione delle correzioni ha riletto i file interi e ha trovato otto rilievi importanti. Ne ho corretti sette, ciascuno con una prova verificata sul codice di prima, salvo dove indicato.

`chiudi-allineamento.ps1` lasciava l'indice pieno quando lo stage, la verifica delle risoluzioni o il commit fallivano. Da lì ogni giro successivo si fermava su «stage preesistente», e il rischio è cresciuto ora che l'hook pre-commit del template arriva in tutti i progetti. Adesso `Svuota-Stage` toglie dallo stage i propri percorsi; prova nell'autotest, 48 su 48.

Un `AGENTS.md` adottato dalla proposta, che contiene già il blocco del template, tornava in conflitto quando il template cambiava il blocco. Ora la registrazione conserva anche `senza_blocco_sha256`, che `verifica-milestone` non legge. In `segna_consegna`, un file tolto dalla passata sotto una cartella generata ora resta della passata, registrato come cancellazione con l'impronta `<assente>`.

Un rifiuto recente non spegneva in Codex la tabella del plugin definita dal progetto fuori dal blocco: ora la spegne, e i due client concordano. Con `pacchetti.json` illeggibile il passo 8c non forza più nessun plugin. La guardia però non si raggiunge: un registro non valido ferma già la passata prima, con un errore pulito. La prova verifica quel comportamento, e la controprova della guardia non può cadere.

In `verifica-milestone.py`, durante un'unione la consegna si leggeva sul solo stage, e il marcatore dei file in sospeso fuori dallo stage si cancellava da sé. Ora si legge sull'elenco intero degli sporchi; prova in `test_milestone_scope.py`. Il `settori.json` pubblicato passava al gate senza validazione: ora la passata usa `valida_settori()`, estratta da `carica_settori()`, e un file malformato diventa il conflitto «gate non calcolabile» invece di un debito zero; prova in `test_settori_gate.py`.

Rimandato: `--prova-chiusura` non esegue né la verifica delle risoluzioni nello stage né il pre-commit del progetto. Così `chiudi -SoloControlli` può dire verde e poi la chiusura vera fermarsi. È una voce aperta per il proprietario.

Correzione mia: aggiungendo righe LF a `test_settori_gate.py` l'ho reso misto, e misurando male l'ho convertito tutto in CRLF; poi l'ho riportato a LF, coerente con il suo attributo `eol=lf`. Il file è nuovo di stanotte e non è tracciato.

**File:** `.claude/templates/tools/chiudi-allineamento.ps1`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/verifica-pacchetti.py`, `.claude/templates/tools/tests/test_segna_consegna.py`, `.claude/templates/tools/tests/test_plugin_progetto.py`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/templates/tools/tests/test_settori_gate.py`.

**Template:** nessuna.

Correzione alla voce precedente: la suite ha fatto cadere `test_legacy_record_without_local_signature_is_remeasured`. La sola `senza_blocco_sha256` convalidava un record a cui mancava la firma del contenuto, che invece va rimisurato. Ora la firma senza blocco vale solo accanto a `locale_sha256_lf`. Suite collegate prima della correzione: su Windows 167 passate, 5 saltate e questa sola caduta; su WSL 157 passate, 15 saltate e la stessa caduta. Dopo la correzione: 10 su 10 su entrambi i sistemi nei due file coinvolti.

## 2026-12-23 - Sesta revisione: sei rilievi, tutti corretti

La sesta `/code-review` ha trovato sei rilievi importanti. Li ho corretti tutti, e i primi quattro hanno una prova che cade sul codice di prima.

1. La chiusura a secco ora esegue la verifica delle risoluzioni sulla copia dell'indice: chiude la voce rimandata al passo 51. In più, un'unione aperta senza niente in stage si ferma in `controlla` con un messaggio uguale nei due casi: prima la prova a secco diceva verde e lo stage vero si fermava su «stage diverso».
2. `--risolto AGENTS.md` firmava il file prima che i passi 8e e dell'indice vi aggiungessero il blocco, e il commit si sarebbe fermato su una risoluzione incoerente. Ora la firma si riprende sul contenuto finale; prova in `test_agents_blocco.py`.
3. Con `settings.json` illeggibile, il blocco Codex non accende più i plugin che il registro dice rifiutati.
4. `stage_da_elenco` segna eseguibili gli hook di primo livello, come già faceva `chiudi-allineamento`.

5. Il passo 8c applica la migrazione dei rifiuti sopra una versione del registro già in coda. Nessuna prova copre questo caso: oggi nessun passo precedente mette in coda `pacchetti.json`.
6. In `allinea-tutti.ps1` l'elenco dei percorsi ammessi comprende ora `.githooks/`, `.gitattributes` e `.gitignore`. Senza questa correzione ogni progetto che riceve gli hook sarebbe finito `fuori-perimetro` e la consegna non si sarebbe committata. La correzione sta nel corpo dello script, che l'autotest non esercita: resta da vedere alla prossima passata in blocco.

**File:** `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/allinea-tutti.ps1`, `.claude/templates/tools/tests/test_prova_chiusura.py`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/tests/test_plugin_progetto.py`.

**Template:** nessuna.

## 2026-12-23 - Settima revisione: quattro rilievi, tutti corretti, più due difetti di lint

La corsa 18 dei controlli di chiusura si è fermata su `lint-strumenti.py`: un `import` doppio in `test_agents_blocco.py` e una `lambda` assegnata in `test_segna_consegna.py`, entrambi miei. Li ho corretti.

La settima `/code-review` ha trovato quattro rilievi importanti, tutti corretti. Ciascuno ha una prova che cade sul codice di prima.

1. Il passo 5c aggiunge `*.conflitto` alle righe private del `.gitignore`. Prima, dopo una passata in blocco, un `chiudi` ordinario avrebbe committato le proposte di fusione con dentro i marcatori di conflitto.
2. La nuova firma dei file risolti a mano vale solo con `--applica`. Senza, la passata non scrive niente e la firma registrata deve restare quella del disco.
3. In `verifica-ripresa.py` l'avviso di apertura sulla consegna in sospeso applica lo stesso filtro per impronte di `verifica-milestone`. Prima diceva del template un file che il progetto aveva cambiato dopo la passata.
4. I passi bloccanti dell'hook pre-commit, `segreti` e `identita-personali`, cercano lo strumento nelle stesse cartelle di `chiudi`: in un progetto `tools/` e `scripts/`, nel bundle del template anche la copia dei modelli. Prima, in un progetto, usavano la copia dei modelli che `chiudi` non lancia: un «Controlli verdi» poteva precedere un commit rifiutato, per esempio dove manca gitleaks. La copia del template in `.githooks/pre-commit.d/identita-personali` è allineata al modello.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/readme-sync/githooks/pre-commit.d/segreti`, `.claude/templates/readme-sync/githooks/pre-commit.d/identita-personali`, `.githooks/pre-commit.d/identita-personali`, `.claude/templates/tools/tests/test_allinea_dal_template.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/tests/test_segna_consegna.py`, `.claude/templates/tools/tests/test_hook_git_progetto.py`.

**Template:** nessuna.

## 2026-12-23 - Ottava revisione: annullata una mia correzione sbagliata, cinque rilievi corretti

Correzione a una mia voce precedente. Il passo 4 della settima revisione, cioè i passi bloccanti dell'hook ristretti a `tools/` e `scripts/`, spegneva i controlli di segreti e identità in ogni progetto. Ho misurato 45 cartelle con `.claude/templates/tools`: in 39 i due strumenti stanno solo nella copia dei modelli, nelle altre 6 non ci sono affatto, e in nessuna stanno sotto `tools/`. Ho riportato i passi `segreti` e `identita-personali` identici al commit e li ho tolti dalla coda. Il rilievo originale, cioè un verde di `-SoloControlli` seguito da un commit rifiutato dall'hook, lo chiude ora `prova_chiusura`: quando il progetto ha il passo in `.githooks/pre-commit.d/`, lancia lo stesso strumento che l'hook troverebbe (costante `HOOK_STAGE`). Una prova rovesciata in `test_hook_git_progetto.py` garantisce che nel progetto l'hook lanci davvero i controlli, e cade sulla mia versione sbagliata.

Gli altri rilievi dell'ottava `/code-review`:

1. `commit_dichiarato` accetta apici inversi e asterischi fra etichetta e hash. Un'ancora scritta in Markdown risultava assente.
2. Il controllo L-026 sul file di ripresa vecchio prende la data più recente scritta nella testa del file, non la data di modifica, che `--registra` rinnova a ogni chiusura.
3. Una risoluzione di `AGENTS.md` registrata senza `--applica` e poi applicata da una passata che riscrive il blocco ottiene la firma aggiornata. Prima il commit si sarebbe fermato. Per farlo, `firma_senza_blocco` toglie tutti i blocchi generati, compreso l'indice delle capacità.
4. Il controllo del `.gitignore` ignora le esclusioni globali della macchina (`-c core.excludesFile=`).
5. Il bit eseguibile degli hook era già coperto da `chiudi-allineamento` e da `stage_da_elenco`: nessuna modifica.

Ogni correzione ha una prova che cade sul codice di prima.

**File:** `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_prova_chiusura.py`, `.claude/templates/tools/tests/test_hook_git_progetto.py`, `.claude/templates/tools/tests/test_ancore_ripresa.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/tests/test_allinea_dal_template.py`.

**Template:** nessuna.

## 2026-12-23 - Nona revisione: tre rilievi, tutti corretti

1. Il controllo L-026 cercava le date nella testa del file di ripresa, ma lì stava anche l'impronta che `--registra` riscrive con la data di oggi, e il front matter svuotava la testa. Ora impronta e front matter si tolgono prima di cercare le date.
2. Le risoluzioni registrate prima della firma senza blocco la ricevono quando il registro si carica, se il file su disco è ancora quello firmato. La passata che applica la scrive poi nel registro. Senza questo, la prima passata che aggiunge il blocco le riapriva in conflitto.
3. `segna_consegna` misura per intero una cartella generata solo la prima volta. Dopo, i file che la passata rigenera vi entrano per nome dagli esiti di `codex-parita`, e un file aggiunto dal progetto in `.agents/skills/` resta del progetto. La prova precedente sulla cartella rigenerata ora passa il file rigenerato come esito, cioè come fa davvero `codex-parita`.

Ogni correzione ha una prova che cade sul codice di prima.

**File:** `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_ancore_ripresa.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/tests/test_segna_consegna.py`.

**Template:** nessuna.

## 2026-12-23 - Decima revisione: due rilievi, entrambi corretti

1. Con la mia modifica della data, `verifica-ripresa.py --self-test` cadeva su una prova: il file di ripresa della prova non aveva date nella testa. Errore mio: non avevo lanciato la prova automatica dello strumento che stavo cambiando, e una corsa di `chiudi` l'avrebbe fatta cadere. Ora la prova scrive una testa datata e ne ha una nuova, negativa, per una testa senza date: 45 prove su 45.
2. Il controllo del `.gitignore` contava ancora `.git/info/exclude`, che non viaggia con il clone. Ora si usa `check-ignore -v` e vale solo un vero `.gitignore`; la prova `test_info_exclude_non_basta` cade sul codice di prima.

**File:** `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/tests/test_allinea_dal_template.py`.

**Template:** nessuna.

## 2026-12-23 - Undicesima revisione: tre rilievi corretti, e un difetto di fine riga mio

La corsa 19 dei controlli di chiusura si è fermata su `check-eol.py`. Era colpa mia: accodando prove a `test_ancore_ripresa.py` l'avevo lasciato misto, metà CRLF e metà LF. L'ho portato a LF come vuole il suo attributo, e ora `check-eol` non trova file misti su 1321. Il file nuovo è un collegamento fisso anche dentro `_vault/`, e si è corretto insieme.

Rilievi dell'undicesima `/code-review`:

1. `segna_consegna` non attribuisce più alla passata un file che il progetto ha cancellato da una cartella generata. Le cancellazioni della passata arrivano per nome come `RIMOSSO` da `codex-parita`, e un file che manca senza quell'esito conserva l'impronta di prima. La prova sulla cancellazione della passata ora passa il `RIMOSSO`.
2. Il passo 8e sostituisce il blocco di `AGENTS.md` solo se trova una coppia di marcatori completa e in ordine. Un marcatore orfano, doppio o invertito diventa un conflitto: prima la passata aggiungeva un secondo blocco e quella successiva cancellava il testo del progetto fra un inizio orfano e la fine nuova.
3. `verifica-ripresa` legge il file di ripresa in `utf-8-sig`. Con il BOM il front matter non si riconosceva, la testa restava vuota e il controllo L-026 taceva.

Ogni correzione ha una prova che cade sul codice di prima.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/tests/test_segna_consegna.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `.claude/templates/tools/tests/test_ancore_ripresa.py`.

**Template:** nessuna.

## 2026-12-23 - Dodicesima revisione: cinque rilievi, uno infondato

1. Negazione nel `.gitignore`: il rilievo sosteneva che `check-ignore -v` esce con 0 su una riga `!_notes/`. L'ho misurato con `_*/` seguito da `!_notes/` e esce con 1, quindi il rilievo è infondato. La guardia sul `!` resta, innocua. La prova `test_negazione_nel_gitignore_non_conta` passa anche senza, e lo dichiaro.
2. La data del file di ripresa ignora le date future, che sono scadenze e piani, e legge anche una data seguita da un orario (`2026-12-23T10:00`). La prima stesura della prova non distingueva, perché la data `2999` non rientra nel regex `20xx`; corretta in `2099`, ora cade sul codice di prima.
3. `segna_consegna` non misura mai per intero una cartella generata, nemmeno alla prima consegna dopo una chiusura. Le impronte vengono solo dai file che `codex-parita` elenca per nome. Ho adattato le tre prove sulla cartella e ne ho aggiunta una per la prima consegna.
4. Nel `.codex/config.toml` la testata di un plugin si riconosce solo a inizio riga, sia per il blocco gestito sia per la tabella del progetto, e la chiave `enabled` si cerca come chiave e non come sottostringa. Un commento che nominava la testata faceva scrivere `enabled` nella tabella sbagliata.
5. `--risolto` toglie solo il prefisso `./`: `lstrip("./")` trasformava `.githooks/x` in `githooks/x` e un hook in conflitto non si poteva marcare risolto. Nessuna prova: servirebbe un conflitto su un hook.

**File:** `.claude/templates/tools/allinea-dal-template.py`, `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/tests/test_segna_consegna.py`, `.claude/templates/tools/tests/test_ancore_ripresa.py`, `.claude/templates/tools/tests/test_allinea_dal_template.py`, `.claude/templates/tools/tests/test_plugin_progetto.py`.

**Template:** nessuna.

## 2026-12-23 - Tredicesima revisione: un rilievo, corretto

Il filtro delle date future valeva solo per la testa del file di ripresa e non per il work-log. Così una voce datata nel futuro, per esempio un piano o un orario UTC dopo mezzanotte, faceva una divergenza che nessuna riscrittura chiudeva. Ora il filtro vale su entrambi i lati, con la prova `test_voce_futura_del_work_log_non_fa_divergenza`, che cade sul codice di prima. La prova automatica dello strumento usava una voce datata 2999, che il filtro ora scarta: l'ho portata al 2026-06-01, e dà 45 prove su 45. Le revisioni si chiudono qui: la tredicesima ha trovato un rilievo solo, contro gli otto della quinta.

**File:** `.claude/templates/tools/verifica-ripresa.py`, `.claude/templates/tools/tests/test_ancore_ripresa.py`.

**Template:** nessuna.

## 2026-12-23 - Chiusura della notte: verifiche finali e coda pronta

Le revisioni si sono chiuse alla quattordicesima. In tutta la notte i giri di `/code-review high` sono stati tredici su codice, più uno sulle prove. La quattordicesima non trova difetti nell'ultima correzione di `verifica-ripresa.py` e ne trova sei che c'erano già. Li ho rimandati, con le due prove deboli segnalate dalla revisione delle prove, come voci aperte nel piano della notte. Delle prove ne ho corrette tre: la guardia `__main__` in fondo a `test_allinea_dal_template.py`, che lasciava fuori la classe `LivelloPrivatoIgnorato` quando si lancia il file, l'helper `ignorato` senza le esclusioni globali di chi lancia, e l'asserzione su `AGENTS.md.conflitto`, prima quasi vuota.

Verifiche sul codice definitivo:

- suite completa su Windows: 306 passate, 12 saltate;
- suite completa su WSL: 303 passate, 16 saltate;
- `verifica-ripresa --self-test`: 45 su 45;
- autotest di `chiudi-allineamento`: 48 su 48;
- corse 21 e 22 dei controlli di chiusura: «Controlli verdi»;
- prove ritoccate dopo: 53 su 53, e il file lanciato direttamente esce `OK`.

Registro delle revisioni: 81 file di codice su 86 coperti. Restano fuori le due prove ritoccate dopo l'ultima revisione, `test_agents_blocco.py` e `test_allinea_dal_template.py`, e tre pagine HTML della documentazione.

Coda dei commit: 177 percorsi in 14 code, tutti modificati sul disco. `_notes/coda-commit/prepara.py <numero>` scrive `COMMIT-SCOPE.json` con lo head corrente e il messaggio della coda; la coda 01 è già preparata e `--prova-chiusura` la dà passabile (14 file).

**File:** `.claude/templates/tools/tests/test_allinea_dal_template.py`, `.claude/templates/tools/tests/test_agents_blocco.py`, `_notes/coda-commit/prepara.py` (privato), `_notes/richieste/notte-2026-12-22.md` (privato).

**Template:** nessuna.

## 2026-12-23 - Le tre skill toccate dalle lezioni piccole, nominate

Tre skill sono state corrette stanotte con lezioni dei progetti istanziati, coda 14. Il controllo dei raccordi le segnalava perché il work-log non le nominava.

- Skill `fonti-non-recuperabili`: prima di installare uno strumento che automatizza una piattaforma si legge il suo modulo di autenticazione e il suo client HTTP, non il README, e lo si classifica.
- Skill `identita-git`: nuova sezione sul repository aperto da una cartella di rete. Dopo la correzione di CVE-2022-24765 git rifiuta un repository su SMB, e con esso cadono il contesto di `/riprendi`, `chiudi` e gli hook.
- Skill `security-review` del pacchetto `dev-skills`: un vincolo nelle regole di accesso del database non ferma gli script che scrivono con credenziali di amministrazione. Un filtro dei dati personali sugli errori del client non vede i rapporti che compone il browser, cioè CSP, Reporting API e NEL.

**File:** `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`, `.claude/skills/identita-git/RIFERIMENTO.md`, `.claude/templates/dev-skills/skills/security-review/SKILL.md`.

**Template:** nessuna.

## 2026-12-23 - Nome del vault deciso e skill vault per il secondo cervello

Decisione del proprietario: il vault di ogni progetto si chiama `_vault-<nome del progetto>`, e insieme alla memoria del progetto fa da secondo cervello. Questo chiude la domanda lasciata aperta dalla notte, con le lezioni L-005 e L-020 dei progetti istanziati.

Misura prima della modifica, sulle cartelle delle unità D ed E: sei progetti con `_vault` e due con `_vault<nome>` senza trattino.

- `vault-progetto.py`: le funzioni `nome_vault`, `nomi_vecchi`, `cartella_vault` e `porta_al_nome_nuovo`. `--cartella` per difetto vale `_vault-<nome>`. `crea` e `aggiorna` rinominano una cartella vecchia quando è la sola presente, e le note `_legami` seguono il nome effettivo. Sei casi nuovi di autotest, 47 su 47, tre controprove cadute.
- `legami-filoni.py`: stessa logica, e una cartella `_vault*` resta fuori dai documenti pubblicati. Un caso nuovo, 33 su 33, due controprove cadute dopo aver reso la prova più severa.
- `chiudi-sessione.ps1` e `chiudi-sessione.sh`: la verifica del vault parte su `_vault*`, in Bash con `compgen -G`. `settori.json` esclude il prefisso `_vault`.
- Documentazione aggiornata: README del pacchetto, `PACKAGES.md`, `riferimento-voci.json` e il filone `docs/filone-memoria-e-vault.md`, con la sezione della decisione.
- Skill di sistema nuova `vault`, la prima parte della proposta del 2026-12-22. Porta all'agente `vault-progetto.py trova` e `vicini`, che leggono le cartelle vere senza Obsidian, e prescrive i rimandi come collegamenti. Ha il wrapper Codex e la voce d'indice.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`, `.claude/templates/vault-di-progetto/README.md`, `.claude/templates/tools/legami-filoni.py`, `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/settori.json`, `.claude/templates/PACKAGES.md`, `.claude/templates/riferimento-voci.json`, `docs/filone-memoria-e-vault.md`, `.claude/skills/vault/SKILL.md`, `.agents/skills/vault/SKILL.md`.

**Template:** nessuna.

## 2026-12-23 - Due revisioni sul nome del vault: otto rilievi corretti

Prima revisione, cinque rilievi.

1. La rinomina poteva far uscire il vault dal `.gitignore`. Un `.gitignore` che ignorava soltanto `_vault/` avrebbe lasciato nel commit di un repository pubblico la configurazione di Obsidian e i collegamenti, che contengono percorsi locali. Ora `porta_al_nome_nuovo` aggiunge `_vault*/` prima di rinominare, e il `.gitignore` del template passa da `_vault/` a `_vault*/`.
2. Una rinomina negata, per esempio con Obsidian aperto su Windows, fermava tutto il comando. Ora il vault resta dov'era e il comando prosegue sulla cartella vecchia.
3. Il vault di un progetto rinominato, cioè `_vault-<nome di prima>`, non veniva riconosciuto.
4. Una cartella vera dove andrebbe un collegamento fermava `aggiorna` prima dei plugin. Ora la segnala con una riga «DA FARE».
5. In `chiudi`, se lo stage falliva dopo `git add`, l'indice restava pieno e il `chiudi` successivo si fermava su «stage già presente». Il difetto c'era in entrambe le varianti, PowerShell e Bash. L'ho corretto alla fonte, in `stage_da_elenco` di `verifica-milestone.py`, che svuota l'indice, con la prova `test_stage_fallito_dopo_git_add_lascia_l_indice_vuoto`.

Seconda revisione, tre rilievi.

1. La migrazione poteva rinominare una cartella `_vault` di segreti o un vault di appunti tenuto nel progetto. Ora vale solo una vista creata dallo strumento, cioè una cartella con `.obsidian` e almeno uno dei collegamenti. Con due vault vecchi non sceglie da sola e chiede `--cartella`.
2. Dopo una copia o una rinomina del progetto, i collegamenti puntavano ancora al progetto di prima, e in Obsidian si sarebbe scritto nella memoria dell'altro progetto. Ora `aggiorna` rifà i collegamenti che puntano altrove.
3. `vicini` non seguiva i collegamenti che Obsidian scrive con i nomi delle cartelle del vault, per esempio `../memoria/index.md`. Ora li riporta al file vero.

`legami-filoni.py` segue la stessa regola per le cartelle `_vault*`.

Verifiche: autotest di `vault-progetto.py` 55 su 55, con ogni caso nuovo provato a cadere sul codice di prima; `legami-filoni.py` 33 su 33. Le prove della rinomina ora usano vault con collegamenti veri, come quelli che lo strumento crea.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`, `.claude/templates/tools/legami-filoni.py`, `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.gitignore`.

**Template:** nessuna.

## 2026-12-23 - Terza e quarta revisione sul vault: regole più semplici

Il terzo giro ha trovato otto rilievi e il quarto tre. Il risultato sono regole più semplici.

- `--cartella` vuol dire sempre «usa questa cartella» e non rinomina mai niente.
- Da sole si rinominano soltanto le due forme storiche, `_vault` e `_vault<nome>`, e solo se sono viste create dallo strumento, cioè con `.obsidian` e almeno un collegamento.
- Un'altra cartella `_vault*`, come un vault chiamato così di proposito o quello di un progetto rinominato, si usa così com'è e si rinomina solo con l'opzione nuova `--migra`.
- Con due forme storiche presenti, `crea` e `aggiorna` si fermano e chiedono `--migra`.
- `legami-filoni.py` sceglie la cartella attraverso `vault-progetto.py`, così i due strumenti scelgono sempre la stessa.
- I collegamenti che puntano a un altro progetto si rifanno anche in `crea`. Se il collegamento nuovo non si crea, si rimette il vecchio e si segnala.
- `vicini` legge un collegamento nella forma del vault solo se la lettura nel repository non arriva a un file, e lo cerca con le sole chiavi del vault, mai per nome.
- Da WSL, su un disco di Windows, i collegamenti non si toccano, perché Windows non seguirebbe un collegamento simbolico creato da Linux.
- `legami-filoni.py --scrivi` non conta come riscritto un file che `rigenera_sicuro` ha rifiutato, e dice quale.

Autotest di `vault-progetto.py`: 60 su 60. Ogni caso nuovo è provato a cadere sul codice di prima, con due eccezioni dichiarate:

- la chiamata di `crea` con il rifacimento dei collegamenti, coperta solo attraverso `aggiorna`, che usa la stessa funzione;
- il messaggio FERMO di `legami-filoni.py`, senza prova.

Una controprova non cade per una ragione valida: dopo il cambio di regole la condizione su `--cartella` è ridondante.

Correzioni dalla corsa 23 dei controlli:

- l'indirizzo di prova in `test_milestone_scope.py` usa ora un esempio ammesso;
- la skill `vault` non nomina più una cartella che il template non ha;
- `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md` e `docs/guida-grafica.html` sono rigenerati con i loro strumenti.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`, `.claude/templates/tools/legami-filoni.py`, `.claude/templates/tools/tests/test_milestone_scope.py`, `.claude/skills/vault/SKILL.md`, `.agents/skills/vault/SKILL.md`, `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md`, `docs/guida-grafica.html`.

**Template:** nessuna.

## 2026-12-23 - Quinta revisione sul vault: tolta la scelta automatica di altre cartelle

La quinta revisione ha trovato sei rilievi, quasi tutti nati dalla regola che riconosceva da sola qualunque cartella `_vault*` con `.obsidian` e un collegamento. Applicando il criterio del minimo che funziona, la regola è tolta.

- Da sole si riconoscono e si rinominano solo `_vault` e `_vault<nome>`, e solo se sono viste create dallo strumento.
- Ogni altra cartella si usa con `--cartella` o si porta al nome nuovo con `--migra`. Così un vault di appunti non può più finire scelto, ricollegato o svuotato da `togli`.
- Il `.gitignore` riceve solo il nome nuovo, e solo con `--ignora`. Senza `--ignora`, una rinomina che git non ignorerebbe non avviene, e lo strumento lo dice.
- Senza git installato la rinomina non si ferma con un errore.
- `--migra` con il nome nuovo già presente si ferma e lo dice.
- Se un collegamento tolto non si può rimettere, lo dice in una riga propria, e non lo ricollega a sé stesso.
- Il test per WSL accetta anche la radice del disco, `/mnt/c`.

Autotest 63 su 63, con quattro controprove che cadono.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`.

**Template:** nessuna.

## 2026-12-23 - Sesta revisione sul vault: tolta la rinomina automatica

La sesta revisione ha trovato altri sei casi limite, tutti dentro la rinomina automatica:

- git che rifiuta il repository da WSL con il codice 128;
- un nome di progetto con caratteri speciali di `.gitignore`;
- un'esclusione globale di git che non viaggia con il repository;
- una cartella col nome nuovo ma vuota;
- una rinomina rifiutata dopo la quale si lavorava sulla cartella sbagliata;
- un collegamento che non si toglie e fermava `aggiorna`.

In sei giri la rinomina ha continuato a produrre casi nuovi, e il rischio comune era sempre lo stesso: un vault non ignorato da git che entra nel commit di un repository pubblico. La rinomina è stata quindi tolta.

- Un vault col nome di prima, `_vault` o `_vault<nome>`, continua a funzionare. `crea`, `aggiorna` e `verifica` stampano un avviso con i due comandi per passare al nome nuovo, `togli --cartella <vecchia>` e poi `crea --ignora`.
- Con due forme di prima presenti, lo strumento non ne sceglie nessuna e chiede `--cartella`.
- Una cartella col nome nuovo vale come vault solo se ha `.obsidian`.
- La riga che `crea` aggiunge al `.gitignore` tratta il nome come letterale. Dopo averla scritta, `crea` verifica con `git check-ignore` che la cartella sia davvero ignorata.
- Un collegamento che non si toglie diventa una riga DA FARE e non ferma più `aggiorna`.

Autotest 60 su 60. Le controprove cadono tutte tranne una, sulla stampa dell'avviso, che dipende dal ramo `verifica` già coperto da un altro caso. Aggiornati il documento del filone, il README del pacchetto e la skill `vault`.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`, `.claude/templates/vault-di-progetto/README.md`, `.claude/skills/vault/SKILL.md`, `.agents/skills/vault/SKILL.md`, `docs/filone-memoria-e-vault.md`.

**Template:** L-001: quando una funzione accumula casi limite a ogni revisione, si toglie la funzione invece di aggiungere la difesa successiva.

## 2026-12-23 - Settima revisione sul vault: cinque rilievi corretti

1. Il passaggio al nome nuovo che consigliavo, `togli` e poi `crea`, cancellava la configurazione di Obsidian. L'avviso dice ora di aggiungere il nome nuovo al `.gitignore`, chiudere Obsidian, rinominare la cartella a mano e lanciare `aggiorna`, così la configurazione resta.
2. Con due vault di prima, `verifica --avviso` usciva con 2 e fermava `chiudi`. Ora avvisa ed esce con zero, e con `--vault` il controllo non si applica.
3. Un progetto rinominato perdeva il vault e `crea` ne faceva un secondo. Ora, se il vault col nome nuovo manca e c'è un'altra vista `_vault*`, lo strumento si ferma, la indica e chiede `--cartella`.
4. Un collegamento verso un'altra cartella che in questo progetto non esiste si toglie, invece di restare a puntare all'altro progetto.
5. Se il percorso di un collegamento non si risolve, `aggiorna` non si ferma più.

Autotest 63 su 63. Le quattro controprove cadono; una fa crollare lo strumento, quindi anch'essa viene vista. Allineati il documento del filone, il README del pacchetto e la skill `vault`.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`, `.claude/templates/vault-di-progetto/README.md`, `.claude/skills/vault/SKILL.md`, `.agents/skills/vault/SKILL.md`, `docs/filone-memoria-e-vault.md`.

**Template:** nessuna.

## 2026-12-23 - Ottava revisione sul vault: tre rilievi corretti

1. `verifica` non vedeva un collegamento verso un altro progetto quando qui la cartella corrispondente manca. Ora lo segnala, e `chiudi` lo mostra con `--avviso`.
2. Il messaggio per un progetto rinominato diceva di rinominare a mano il vault senza dire di aggiungere prima la riga al `.gitignore`. Ora la riga c'è, come nell'avviso del nome di prima.
3. In un progetto alla radice di un disco, il nome del vault diventava `_vault-` e la forma storica si contava due volte. Ora il nome è `_vault-progetto` e la forma non si duplica.

Autotest 66 su 66. Le tre controprove cadono. La deduplicazione della forma storica alla radice di un disco non ha una prova, perché richiederebbe di creare cartelle nella radice di un disco.

**File:** `.claude/templates/vault-di-progetto/tools/vault-progetto.py`.

**Template:** nessuna.

## 2026-12-23 - Coda 01 chiusa, passo 01b fatto a metà

La coda 01 è committata e spinta come `51b0d04`. Nel passo 01b il bit di esecuzione è arrivato a 3 hook su 8, per due ragioni.

1. Le righe di comando superavano i cento caratteri e, incollate, si sono spezzate.
2. `git update-index --chmod` ha portato nel commit `c83f6b8` anche le 4 righe non committate di `readme-sync/githooks/pre-commit`, che appartenevano alla coda 14. Il contenuto è giusto e già revisionato; il file è uscito dalla coda 14.

I cinque hook rimasti si consegnano uno per riga. Il work-log entra ora nella coda 14, perché la coda 01 ne ha già committato la versione precedente.

**File:** `_notes/coda-commit/14-lezioni-piccole.scope.json`, `.claude/memory/lezioni-template.md`.

**Template:** L-002.

## 2026-12-23 - Il wipe di chiudi non partiva nel template

Dopo ogni `chiudi` del template comparivano righe `Warning: 'N' is not in the list of known options ... Electron/Chromium`. La causa sta in `chiudi-sessione.ps1`: nel ramo del template la variabile `$ps`, che tiene il percorso di PowerShell, veniva riassegnata al percorso di `passata-in-sospeso.py`. Da quel punto `& $ps -NoProfile ... -File session-end-wipe.ps1` apriva il file `.py` con il programma associato, un editor Electron, invece di eseguire il wipe. Il codice di uscita restava 0, quindi la riga diceva «ok». Nei progetti il ramo non c'è, e il wipe girava.

Correzione: la variabile del ramo si chiama `$passata`. La nuova prova `tests/test_chiudi_ps_unico.py` fallisce se `$ps` viene riassegnata dopo la testa dello script, e cade se si rimette la riga di prima. L'autotest di `chiudi-sessione.ps1` è verde.

**File:** `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/tests/test_chiudi_ps_unico.py`, `_notes/coda-commit/06-M3.scope.json`.

**Template:** L-003.

## 2026-12-27 - Password e chiavi si controllano davvero nei progetti (L-032, L-034), e la raccolta delle lezioni trova i progetti spostati (L-033)

Le tre lezioni vengono da un progetto istanziato. Fino a oggi `presidio-segreti.py` arrivava nei progetti ma quasi niente lo eseguiva: il gancio globale non lo conosceva, `chiudi` lo cercava solo in `tools/` e `scripts/`, e il passo `segreti` usciva con 0 quando non poteva guardare. Con le prove nuove sul codice di prima, 8 casi su 10 erano rossi.

Che cosa cambia:

1. Il gancio globale lancia il controllo con la copia del template in ogni repository, anche mai allineato. Se mancano Python, il template, uno dei due strumenti o gitleaks, il commit si ferma e dice che cosa manca. La politica precedente, lasciar passare quando il gancio non può lavorare, era documentata: il cambio per gli strumenti viene da L-032, quello per Python è una proposta dell'agente da confermare.
2. `chiudi-sessione.ps1` e `.sh` cercano i due controlli di sicurezza anche in `.claude/templates/tools` e si fermano se mancano. La prova a secco di `verifica-milestone.py` fa lo stesso. Dove manca l'elenco delle identità della macchina, ora si ferma anche `chiudi`.
3. Il passo `segreti` esce con 1 se manca Python o lo strumento, e da oggi c'è anche nel `.githooks` del template, che non lo aveva: lì un commit a mano non cercava password e chiavi.
4. Il rapporto di gitleaks va in `_notes/sicurezza/` solo dove git ignora quel percorso, altrimenti in una cartella temporanea.
5. Due esempi del template scambiati per segreti, in `rileva-endpoint.py` e `verifica-ambiente-test.py`, sono riscritti, e una prova controlla tutti i file consegnati.
6. `lezioni-template.py raccogli` cerca i progetti per nome accanto al template e sotto le radici della macchina, e non dichiara più zero lezioni se non ha letto nessun progetto. Misura con `raccogli --solo-locali` su questo computer: 28 progetti letti e 183 lezioni aperte in 7 progetti, contro 0 su 0 di prima; 17 progetti registrati sul disco `D:` restano non letti.
7. Un gitleaks precedente alla 8.19, come quello dei pacchetti di Debian e Ubuntu, esce con 1 senza cercare niente (L-034). Il rapporto precedente si toglie prima della corsa, il controllo si ferma e nomina la versione che serve, `--programma` riconosce il programma vecchio, e il consiglio per Linux non è più il pacchetto della distribuzione. Provato con un gitleaks simulato, non con una 8.16 vera.

Trovati lungo la strada: `test_agents_blocco.py` era rosso perché faceva un commit senza cambi, ed è corretto con `--allow-empty`; `conftest.py` isola le prove dalla configurazione globale di git; lanciate da PowerShell le prove nuove si saltavano tutte, perché lì `sh` non è nel PATH, e la parità risultava verde senza aver provato niente.

Verifica: `test_segreti_nei_progetti.py` 11 su 11, 10 delle quali anche da PowerShell, autotest di `presidio-segreti.py` verde, autotest di `lezioni-template.py` 21 su 21. Suite intera di `tools/tests`: 316 verdi, 12 saltate, 4 rosse in `test_milestone_scope.py`, i cui progetti finti non avevano i due controlli di sicurezza; corretta la fixture, il file rilanciato dà 27 verdi e 5 saltate. Quelle corse usavano un esecutore minimo temporaneo, perché pytest mancava. Installati lo stesso giorno pytest 9.2.0, markdown-it-py 4.4.0 e ruff 0.17.8, su richiesta del proprietario, la suite intera con pytest dà 322 verdi, 12 saltate e nessuna rossa. Anche `chiudi -SoloControlli` è verde sull'albero intero, in 14 minuti. Quel verde valeva solo dentro l'app: `pip install --user` lanciato dall'app desktop di Claude scrive in una copia privata di `AppData`, che il terminale del proprietario non vede, e il suo `chiudi` si è fermato su `md-unwrap.py`, `lint-strumenti.py` e `verifica-parita.py`. I pacchetti sono stati reinstallati dal pannello Terminale, che scrive nella cartella vera, e i tre controlli sono verdi anche lì. Un programma che serve al proprietario si installa e si prova dal suo terminale, non dagli strumenti dell'agente. `chiudi-sessione.sh` è provato a mano con Git Bash e non su Linux.

**File:** `.claude/templates/gancio-globale/hooks/pre-commit`, `.claude/templates/tools/chiudi-sessione.ps1`, `.claude/templates/tools/chiudi-sessione.sh`, `.claude/templates/tools/presidio-segreti.py`, `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/lezioni-template.py`, `.claude/templates/readme-sync/githooks/pre-commit.d/segreti`, `.githooks/pre-commit.d/segreti`, `.claude/templates/parita-client.json`, `.claude/templates/tools/tests/test_segreti_nei_progetti.py`.

**Template:** nessuna.

## 2026-12-27 - Le altre lezioni dello stesso progetto, da L-018 a L-036

Lezioni recepite nel testo e nel codice, non ancora chiuse nel registro: `lezioni-recepite.json` porta modifiche non committate di un'altra sessione.

1. L-030, primo punto: `verifica-milestone.py` non conta più un file riscritto con gli stessi contenuti e fine riga diversi, che `git status` elenca e `git add` ignora. Resta un caso: se nell'albero c'è solo un file così, `chiudi` arriva alla conferma con 0 file e poi si ferma senza committare.
2. L-030, secondo punto: gli hook generati per Codex cercano il ponte risalendo dalla cartella della sessione. Prima, da una sottocartella, non partivano e i divieti non si applicavano. Il testo del comando è cambiato, quindi Codex potrebbe chiedere di nuovo l'approvazione con `/hooks`: non verificato con il client acceso.
3. L-030, altri punti: i cinque divieti su git del modello di `settings.json` valgono anche per lo strumento PowerShell; la sezione 6 di `PROJECT-SYSTEM.md` avverte che `*token*` in `.gitignore` esclude `token-economy.md`. I divieti nuovi arrivano ai progetti nuovi: la passata non li fonde in quelli esistenti.
4. L-020: `Installa-Codex.ps1` e `Avvia-Codex.ps1` stampano il comando con il percorso intero.
5. L-028: quando ferma un commit con un elenco senza righe `ambito:`, il controllo delle identità dice che ogni repository vale come di lavoro. Il rifiuto proposto dalla lezione non c'è: sulle macchine di solo lavoro un elenco senza ambito è la configurazione giusta.
6. L-019, da L-021 a L-025, L-027, L-029, L-031, L-035 e L-036 stanno in una sezione nuova di `prove-che-misurano/RIFERIMENTO.md`. L-026 è coperta da L-032.
7. L-018 e il terzo punto di L-030 toccano `Test-Anonymization.py`, modificato anche dall'altra sessione. La correzione è pronta e provata su una copia, come `_notes/coda-commit/32-anonimizzazione.patch`: 35 casi di autotest e 3 prove nuove verdi, le stesse 3 rosse con lo strumento di prima. Non è applicata.

Verifica: `test_milestone_scope.py` 28 verdi e 5 saltate, autotest di `codex-parita.py` 22 su 22 con la prova da una sottocartella, autotest di `test-identita-personali.py` 39 su 39. I controlli di `chiudi` sono stati lanciati con `-SoloControlli` e l'esecutore temporaneo al posto di pytest: verdi, parità compresa, tranne `md-unwrap.py` e `lint-strumenti.py`, che chiedono markdown-it-py e ruff, assenti su questo computer, e `test-identita-personali.py`, che ha fermato il nome di un progetto personale in questo registro, poi tolto. Nella stessa corsa una prova nuova lasciava una cartella `Microsoft/` nella radice, perché la sua home finta non aveva `AppData/Local`: corretta.

**File:** `.claude/templates/tools/verifica-milestone.py`, `.claude/templates/tools/codex-parita.py`, `.claude/templates/tools/test-parita.py`, `.claude/templates/tools/test-identita-personali.py`, `.claude/templates/settings.json`, `.claude/templates/agenti-terminale/tools/Installa-Codex.ps1`, `.claude/templates/agenti-terminale/tools/Avvia-Codex.ps1`, `.claude/skills/prove-che-misurano/RIFERIMENTO.md`, `.claude/rules/security-permissions.md`, `.claude/PROJECT-SYSTEM.md`, `.codex/hooks.json`.

**Template:** nessuna.

## 2026-12-27 - Primo commit pubblicato, CI letta e lezioni di sicurezza chiuse

Il lavoro della sessione del 23 dicembre è nel commit `d11dabe`, arrivato su `origin/main`. La CI `prove-strumenti` era rossa già dal 23 dicembre. Dieci prove di `test_agents_blocco.py` cadevano su Linux e su Windows perché il commit di prova era vuoto quando il blocco del template era già pubblicato: le corregge `--allow-empty`, che parte con questo commit. L'undicesima, `test_sei_scenari` di `test_wipe_per_sessione_linux.py`, cade solo su Linux, e la causa sta nella voce seguente. In CI manca gitleaks, quindi le prove di `test_segreti_nei_progetti.py` lì si saltano: il verde della CI non le misura.

Recepite L-026, L-032, L-033 e L-034 del progetto che le ha registrate; le altre si chiudono con il commit che le attua. Il README degli strumenti descrive il comportamento nuovo di `presidio-segreti.py`, `chiudi-sessione` e `lezioni-template.py`.

**File:** `.claude/templates/lezioni-recepite.json`, `.claude/templates/tools/README.md`, `.claude/memory/progress.md`.

**Template:** nessuna.

## 2026-12-27 - La prova del wipe su Linux cadeva perché la sessione finta non partiva

`test_sei_scenari` finge una sessione aperta con una copia di `sleep` chiamata `claude`. Il runner della CI è Ubuntu 26.04, dove `sleep` è un programma unico con gli altri comandi di base e sceglie che cosa fare dal proprio nome: il registro della corsa 52152908360 riporta `coreutils: unknown program 'claude'`. Il processo usciva subito, non c'era nessuna sessione da proteggere e il wipe puliva, come deve. Lo script `session-end-wipe.sh` non aveva il difetto e non è cambiato.

La sessione finta è ora una copia di `bash` che attende sull'ingresso, e la prova controlla che i due processi finti siano vivi prima di misurare: se non partono cade lì, con il motivo. Su Windows la prova si salta, quindi la correzione non è verificata finché non gira la CI su Linux; i passi successivi al primo scenario non sono mai stati eseguiti su Ubuntu 26.04 e possono mostrare altre differenze.

**File:** `.claude/templates/tools/tests/test_wipe_per_sessione_linux.py`.

**Template:** nessuna.

## 2026-12-27 - Una seconda prova rossa su Linux dopo il commit su password e chiavi

La CI del commit `3911637` è verde su Windows, con 311 prove, e rossa su Linux, con 317 verdi e 2 rosse. Una è `test_sei_scenari`, già spiegata sopra. L'altra, `test_commit_requires_confirmation_and_uses_prepared_message` di `test_chiudi_linux.py`, l'ha rotta quel commit: `verifica-milestone.py` ora chiede a git anche i file cambiati rispetto a HEAD, e il git finto della prova rispondeva solo all'elenco dello stage. La chiusura vera non aveva il difetto. Il git finto risponde ora a entrambe le domande.

Su Windows la prova si salta, quindi il percorso è stato riprodotto in Git Bash con lo stesso script e lo stesso git finto: con la versione vecchia dà «Perimetro: 0 file» come la CI, con la nuova arriva al commit. La conferma su Linux resta alla CI.

**File:** `.claude/templates/tools/tests/test_chiudi_linux.py`.

**Template:** nessuna.

## 2026-12-27 - Prove verdi su Linux e lezioni della postazione chiuse

Con il commit `8de0a89` le prove su Ubuntu 26.04 sono verdi: la sessione finta del wipe e il git finto di `chiudi` reggono anche lì, compresi i passi del wipe mai eseguiti prima su quella versione.

Recepite L-019, L-020, da L-021 a L-025, L-027, L-028, L-029, L-031, L-035 e L-036. La correzione di `Test-Anonymization.py` per L-018 e per il terzo punto di L-030 è applicata nell'albero, con 35 casi di autotest e 3 prove nuove verdi; le due lezioni si chiudono con il commit che la contiene.

**File:** `.claude/templates/lezioni-recepite.json`, `.claude/templates/anonymization/tools/Test-Anonymization.py`, `.claude/templates/tools/tests/test_anonimizzazione_perimetro.py`.

**Template:** nessuna.

## 2026-12-29 - Ultima correzione del compito e decisione sul gancio globale

Il commit `0dabc1a` è pubblicato e la CI è verde su Linux e su Windows. L-018 e L-030 si chiudono con la correzione di `Test-Anonymization.py`: legge anche i file con il nome accentato, esce con 2 se git non elenca i file o se non ne ha letto nessuno, e riconosce i percorsi di una cartella utente scritti nella forma di Git Bash, di WSL e di un indirizzo `file:`. Con questa sono recepite tutte le lezioni del compito, da L-018 a L-036.

Decisione del proprietario, 2026-12-27: il gancio globale ferma il commit anche quando manca Python. L'alternativa, lasciarlo passare, avrebbe pubblicato senza controllo.

Resta fuori dal template la copia attiva del gancio in `~/.githooks`, che è ancora del 25 dicembre: la aggiorna il proprietario.

**File:** `.claude/templates/gancio-globale/README.md`, `.claude/templates/lezioni-recepite.json`, `.claude/templates/anonymization/tools/Test-Anonymization.py`, `.claude/templates/tools/tests/test_anonimizzazione_perimetro.py`.

**Template:** nessuna.

## 2026-12-29 - Valori privati fuori dai file distribuiti, con un controllo che li cerca

Recepita la lezione L-001 di un progetto istanziato, confermata in ogni punto. `test-identita-personali.py`, senza opzioni, confronta ora i file sotto `.claude/` anche con colori e caratteri del magazzino dei design system e con i nomi delle cartelle dei progetti, e dice file, riga e genere senza stampare il valore. `chiudi` e la passata lo lanciavano già. Il primo confronto metteva cento nomi in una sola espressione e superava i due minuti; con il filtro per sottostringa le parti misurate stanno in pochi secondi.

Sostituiti con grigi e caratteri di sistema i ripieghi del foglio dei documenti; tolti i valori dalla prosa di `craft-apps`, i numeri della policy di blocco da cinque file e i nomi di progetto in chiaro, anche da due voci precedenti di questo registro e da una consegna. Fuori dall'elenco della lezione il controllo ha trovato un colore del design di lavoro nello stile di esempio. Effetto visibile: una pagina di analisi senza un design scelto esce in grigio.

La revisione del diff ha dato tre rilievi, corretti con la loro prova: dimensioni e pesi letti come caratteri, il cancelletto codificato `%23`, e un magazzino di soli grigi scambiato per assente. Limiti che restano: `rgb()`, la trasparenza e i file fuori da `.claude/`, dove `docs/attese-dai-filoni.json` nomina due progetti.

La storia git pubblicata conserva i valori: i colori dal 2026-10-19 in otto file, compresi i due file completi del design privato poi tolti, i caratteri dal 2026-11-26, ventidue nomi di cartelle di progetto dal 2026-09-22, alcuni forse parole comuni, e i numeri della policy dal 2026-12-02. Riscriverla è una decisione del proprietario, ancora aperta.

**File:** `.claude/templates/tools/test-identita-personali.py`, `.claude/templates/tools/tests/test_valori_privati.py`, `.claude/templates/parita-client.json`, `.claude/templates/lezioni-recepite.json`, `.claude/templates/analisi-codice/assets/documento.css`, `.claude/templates/analisi-codice/tools/documento-genera.py`, `.claude/templates/documento-stampa/tools/documento-stampa.py`, `.claude/templates/tools/render-diagrams.mjs`, `.claude/templates/craft-apps/README.md`, `.claude/rules/browser-senza-finestra.md`.

**Template:** nessuna.
