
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

`allinea-tutti.ps1 -Solo` su pochi progetti non formava il consenso delle righe anteriori alla storia del template e dichiarava conflitti falsi. Con -Solo si aggiungono le righe comuni dell'ultima corsa che le aveva calcolate: su network-design da solo, 5 file tornano SUPERATO invece che CONFLITTO.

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
