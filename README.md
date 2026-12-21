# template-claude-developing

Sistema portabile di contesto, documentazione e version control per progetti gestiti con Claude Code e Codex. Si installa nella radice di un progetto e fa in modo che lo stato del progetto resti interamente recuperabile dal repository in qualsiasi momento e da chiunque lo cloni. La sessione di chat e effimera e si perde alla chiusura; cio che persiste e il contesto strutturato su disco, riletto in automatico a ogni nuova sessione aperta nella stessa cartella.

Questo file e il README della repository GitHub. Serve a far capire cos'e il template a chi lo trova su GitHub. Non viene copiato nei progetti quando si lancia uno dei due prompt: quei prompt importano solo lo standard e il motore, non questo README. Ogni volta che si aggiunge una funzionalità al template, questo README va aggiornato di conseguenza.

## Indice

<!-- sync-readme:toc:start -->
[Da dove si comincia](#da-dove-si-comincia) · [A cosa serve](#a-cosa-serve) · [Come si usa](#come-si-usa) · [README pubblico e controllo automatico](#readme-pubblico-e-controllo-automatico)

<details>
<summary>Tutte le sezioni</summary>

- [Da dove si comincia](#da-dove-si-comincia)
- [A cosa serve](#a-cosa-serve)
- [Come si usa](#come-si-usa)
- [README pubblico e controllo automatico](#readme-pubblico-e-controllo-automatico)
- [Cosa viene installato in un progetto](#cosa-viene-installato-in-un-progetto)
- [I due livelli documentali](#i-due-livelli-documentali)
- [Il motore di riconciliazione](#il-motore-di-riconciliazione)
- [Collaborazione fra agenti anche a sessioni chiuse](#collaborazione-fra-agenti-anche-a-sessioni-chiuse)
- [Ripresa di una sessione](#ripresa-di-una-sessione)
- [Ingestione di documenti voluminosi (.docx, .pdf e affini)](#ingestione-di-documenti-voluminosi-docx-pdf-e-affini)
- [Igiene del version control e identità git](#igiene-del-version-control-e-identità-git)
- [Sicurezza e permessi](#sicurezza-e-permessi)
- [Diagrammi e stile della documentazione](#diagrammi-e-stile-della-documentazione)
- [Forma dei file Markdown (md-unwrap)](#forma-dei-file-markdown-md-unwrap)
- [Igiene dell'auto-memory di Claude Code](#igiene-dellauto-memory-di-claude-code)
- [Più account Claude Code e Codex sulla stessa macchina](#più-account-claude-code-e-codex-sulla-stessa-macchina)
- [Windows o Linux](#windows-o-linux)
- [Screenshot per i passi manuali](#screenshot-per-i-passi-manuali)
- [Comprensione del codice esistente](#comprensione-del-codice-esistente)
- [Software di cui non si ha il sorgente (rea)](#software-di-cui-non-si-ha-il-sorgente-rea)
- [Knowledge wiki: accumulare conoscenza nel tempo](#knowledge-wiki-accumulare-conoscenza-nel-tempo)
- [Libri come skill (book-to-skill)](#libri-come-skill-book-to-skill)
- [Uno stratega d'impresa (stratega-impresa)](#uno-stratega-dimpresa-stratega-impresa)
- [Bibliografia da libri fisici o scansionati (book-bib-extract)](#bibliografia-da-libri-fisici-o-scansionati-book-bib-extract)
- [Ricerca accademica (academic-researcher)](#ricerca-accademica-academic-researcher)
- [Ricerca fondata su fonti proprie (notebooklm-bridge)](#ricerca-fondata-su-fonti-proprie-notebooklm-bridge)
- [Apprendimento guidato (learning-agent)](#apprendimento-guidato-learning-agent)
- [Comprensione guidata di un progetto finito (codebase-learning)](#comprensione-guidata-di-un-progetto-finito-codebase-learning)
- [Riferimento delle opzioni di Claude Code (claude-code-handoff)](#riferimento-delle-opzioni-di-claude-code-claude-code-handoff)
- [Profili di stack (stack-profiles)](#profili-di-stack-stack-profiles)
- [Hook pronti all'uso (hooks-starter)](#hook-pronti-alluso-hooks-starter)
- [Skill di sviluppo (dev-skills)](#skill-di-sviluppo-dev-skills)
- [Automazione headless e su schedulazione (automation-starter)](#automazione-headless-e-su-schedulazione-automation-starter)
- [Agenti di progetto](#agenti-di-progetto)
- [Catalogo di subagent community (agent-catalog)](#catalogo-di-subagent-community-agent-catalog)
- [Lavori estesi a lotti (lavoro-a-lotti)](#lavori-estesi-a-lotti-lavoro-a-lotti)
- [Instradamento automatico dei modelli (instradamento-modelli)](#instradamento-automatico-dei-modelli-instradamento-modelli)
- [Fonti che vivono in canali e catene di discussioni (community-sources)](#fonti-che-vivono-in-canali-e-catene-di-discussioni-community-sources)
- [Voce e trascrizione in locale (voicestudio)](#voce-e-trascrizione-in-locale-voicestudio)
- [Grafica, video e documenti pilotati dall'agente (craft-apps)](#grafica-video-e-documenti-pilotati-dallagente-craft-apps)
- [I due cataloghi esterni di skill (scientific-skills, matt-pocock-skills)](#i-due-cataloghi-esterni-di-skill-scientific-skills-matt-pocock-skills)
- [Ripresa di una sessione dopo una caduta](#ripresa-di-una-sessione-dopo-una-caduta)
- [Separazione fra test e produzione](#separazione-fra-test-e-produzione)
- [Una suite deve raggiungere il servizio di prova](#una-suite-deve-raggiungere-il-servizio-di-prova)
- [Ogni capacità si raggiunge da un gate, e arriva spiegata](#ogni-capacità-si-raggiunge-da-un-gate-e-arriva-spiegata)
- [Linea temporale del progetto (timeline-progetto)](#linea-temporale-del-progetto-timeline-progetto)
- [Ragioni delle scelte tecniche (documentazione-didattica)](#ragioni-delle-scelte-tecniche-documentazione-didattica)
- [Controllo della memoria di progetto (memoria-di-progetto)](#controllo-della-memoria-di-progetto-memoria-di-progetto)
- [Lista del lavoro aperto (roadmap)](#lista-del-lavoro-aperto-roadmap)
- [Il gate dei pacchetti per settore](#il-gate-dei-pacchetti-per-settore)
- [Token economy](#token-economy)
- [Niente AI slop](#niente-ai-slop)
- [Stato delle vulnerabilità dei progetti](#stato-delle-vulnerabilità-dei-progetti)
- [Fonti a monte sorvegliate](#fonti-a-monte-sorvegliate)
- [Componenti del bundle](#componenti-del-bundle)
- [Indice dei README dei pacchetti](#indice-dei-readme-dei-pacchetti)
- [Cosa non finisce nei progetti](#cosa-non-finisce-nei-progetti)
- [Origine](#origine)
- [Come estendere il sistema](#come-estendere-il-sistema)
- [Riferimenti e strumenti open source](#riferimenti-e-strumenti-open-source)
- [Versionamento del repository](#versionamento-del-repository)
- [Studio firmware e piccoli server](#studio-firmware-e-piccoli-server)
- [Allineamento visibile e posta fra agenti](#allineamento-visibile-e-posta-fra-agenti)

</details>
<!-- sync-readme:toc:end -->

## Da dove si comincia

Si comincia da [docs/COME-SI-USA.md](docs/COME-SI-USA.md): una pagina generata che dà, in una riga per cosa, quando serve e come si usa ogni skill, pacchetto e strumento, con i comandi che restano a chi lavora e le regole per spendere pochi token. Questo file è il riferimento di che cosa esiste. Chi cerca invece con quale cadenza si fa che cosa, e quale leva tirare davanti a un sintomo, legga prima [GUIDA-USO.md](GUIDA-USO.md): è la guida pratica, organizzata per obiettivo invece che per inventario, e contiene il calendario delle attività, la tabella che va dal sintomo allo strumento, e le ricette per archetipo di progetto.

## A cosa serve

L'obiettivo e disporre di una base di conoscenza che si aggiorna a ogni avanzamento dello sviluppo, in modo che ogni passo di codice e ogni intervento manuale lascino una traccia versionata e riconciliata, senza dover rileggere per intero la documentazione a ogni sessione. Ogni feature segue lo stesso ciclo: si descrivono gli obiettivi, si produce un piano, si analizzano pro e contro con le mitigazioni, si risolvono le incertezze con domande mirate, e solo allora si implementa. A feature completata si fissa la logica in un documento permanente, si aggiorna il work log e si riallineano le schede tecniche al codice.

## Come si usa

Il punto di ingresso sono i due prompt fissi sotto `.claude/`, da incollare in Claude Code dentro la radice del progetto di destinazione.

`.claude/PROMPT-nuovo-progetto.md` inizializza un progetto nuovo o quasi vuoto. Importa il bundle dello standard e del motore dentro il `.claude` del progetto, poi esegue la skill di inizializzazione che crea l'anatomia minima istanziando i template.

`.claude/PROMPT-allinea-progetto-esistente.md` allinea retroattivamente allo standard un progetto che ha già codice e storia git, senza riscrivere la storia e senza inventare contenuto. Fa l'inventario di cio che esiste, ricostruisce la memoria dalla storia dei commit, e crea le schede mancanti leggendo il codice attuale.

Entrambi i prompt si fermano a chiedere conferma prima di ogni azione difficilmente reversibile o che tocca il version control, e non eseguono mai `git add`, `commit` o `push`: preparano i file e lasciano le operazioni git all'utente.

## README pubblico e controllo automatico

Il pacchetto opzionale `readme-sync` mantiene la navigazione del README pubblico: ricava l'indice dai titoli reali, verifica i link locali e aggiorna i blocchi generati senza riscrivere la prosa. In questo repository legge anche il catalogo per raggruppare tutti i README dei pacchetti per settore e calcolare i conteggi. La skill omonima rilegge codice e documentazione quando cambia una capacità del progetto, corregge le spiegazioni e poi invoca il programma; un controllo deterministico da solo non può decidere se una frase descriva ancora il comportamento reale. Il pacchetto si istanzia nei progetti che hanno scelto di avere un README pubblico. Dettaglio e comandi nel [README del pacchetto](.claude/templates/readme-sync/README.md).

L'hook versionato in `.githooks/pre-commit` copre anche i commit manuali dopo l'attivazione locale con `git config --local core.hooksPath .githooks`: aggiorna i blocchi generati, ma se il file cambia ferma il commit perché la persona possa rivedere il diff e rimettere il README in stage. Esegue poi gli script opzionali in `.githooks/pre-commit.d/`; il passo di `anti-slop` segnala problemi nei file di prosa e interfaccia in stage senza bloccare il commit. L'hook non aggiunge file allo stage né crea commit.

## Cosa viene installato in un progetto

La cartella `.claude/` e il centro di controllo del progetto, tenuto all'essenziale. La struttura canonica, da adottare nella forma minima e da estendere solo quando serve, e descritta per intero in `.claude/PROJECT-SYSTEM.md`. In sintesi un progetto inizializzato ottiene un `CLAUDE.md` di radice che indicizza i file satellite tracciati, un `AGENTS.md` che rende quelle istruzioni native anche per Codex senza duplicarle, un `CLAUDE.local.md` ignorato per gli override personali, e sotto `.claude/` le cartelle `rules`, `skills`, `agents`, `commands`, l'eventuale `hooks`, una cartella `memory` con `index.md`, `progress.md` e `decisions.md`, e una cartella `context` con le schede tecniche `STACK.md`, `design-and-security.md`, `deployment.md`, `dev-testing.md`, `current-work.md`, `roadmap.md` e i diagrammi. Le skill canoniche sotto `.claude/skills/` vengono esposte a Codex tramite wrapper generati sotto `.agents/skills/`; lo strumento `sync-codex-skills.py` impedisce che le due superfici divergano. Il livello privato e verboso vive in `_notes/`, ignorato da git. Dal29/10/2026 il controllo degli adattatori verifica anche AGENTS.md e ripristina il ponte mancante dal modello; la normale passata lo gestisce nei progetti già Codex, conservando le personalizzazioni. Il difetto riprodotto, le regressioni e la distribuzione sono nella [scheda del ponte Codex](docs/correzione-ponte-codex.md).

## I due livelli documentali

Il sistema separa cio che è tracciato da cio che resta locale, con un principio unico. Un documento e tracciato se e conoscenza tecnica che un qualsiasi contributore deve poter recuperare da un clone ed è sicuro pubblicarlo. Resta in `_notes/`, ignorato, se e narrativa personale, materiale transitorio o contenuto sensibile. Questo garantisce la recuperabilità totale, perché tutto cio che serve a ricostruire lo stato finisce nei commit, mentre in locale resta solo il rumore.

## Il motore di riconciliazione

Ogni scheda tecnica tracciata porta in testa un blocco di metadati che la ancora a un commit e ne misura la divergenza rispetto allo stato attuale del repository. La skill `sync-context` legge l'ultimo commit verificato e i percorsi coperti da ciascuna scheda, esegue un confronto ristretto a quei percorsi, e classifica la scheda come aggiornata, da aggiornare oppure obsoleta, proponendo un intervento mirato senza mai rigenerare i documenti da zero e senza scrivere su git. A ogni passo significativo si aggiornano le schede impattate, si porta avanti il commit di verifica, si aggiorna lo snapshot in `memory/index.md` e si appende una voce a `memory/progress.md`.

## Collaborazione fra agenti anche a sessioni chiuse

Le [consegne persistenti](docs/collaborazione-persistente.md) conservano nel progetto lavoro, riferimenti e prossimi passi, anche senza un destinatario attivo. La ripresa segnala consegne da riconciliare e incarichi aperti. Prese in carico, subentri e ricevute restano tracciati; il passaggio fra computer richiede il trasferimento autorizzato del codice e dei riferimenti privati. La posta fra sessioni è un avviso, non la memoria.

## Ripresa di una sessione

A inizio sessione lo stato si recupera leggendo per primo `.claude/memory/index.md`, che da il branch, il commit di riferimento, lo stato di verifica di ogni scheda e il punto di ripresa come prossima azione concreta. Si legge poi `context/current-work.md` se c'è una feature attiva, si invoca `sync-context` per misurare la divergenza, e si leggono solo le schede pertinenti al task. Il prompt di ripresa privato `_notes/RESUME-PROMPT.md` si aggiorna alla fine di ogni sessione con lo stato raggiunto e con il prompt da incollare alla riapertura.

## Ingestione di documenti voluminosi (.docx, .pdf e affini)

Un documento di contesto voluminoso non si legge mai per intero, sia esso `.docx` o `.pdf`. Si estrae il contenuto una sola volta in una cartella scratch ignorata e si caricano solo le porzioni utili al task. La data di riconciliazione, il nome del documento sorgente e l'esito si annotano in `memory/progress.md`. Sono previste anche le direzioni inverse, da repository a Word per i deliverable e da Word a mirror Markdown versionato quando il Word e la fonte di verità umana.

Quando i documenti da consultare sono più di uno, il pacchetto opzionale `doc-ingest` (vedi `.claude/templates/doc-ingest/`) automatizza l'estrazione a corpus intero: converte `.pdf`, `.docx`, `.pptx`, `.xlsx` e `.html` in una cache Markdown locale con un manifest a content-hash che salta i file invariati tra una corsa e l'altra, e rigenera a ogni corsa un indice `_INDEX.md` con titoli, conteggi e stato di ciascun documento: lo scheletro di Livello 1 della disclosure progressiva descritta nella sezione "Token economy" qui sotto. E interamente locale e a zero consumo di token; una modalità accurata e un fallback OCR sono disponibili come flag opzionali per i PDF più difficili. La modalità esplicita `--compression auto` sceglie il mirror più piccolo fra testo, gzip, BZip2 e XZ con recupero verificato, mentre `--read-cache` lo legge senza estrarlo su disco. Il supporto `cache-storage.py` misura e comprime cache esistenti, preservando byte o pixel secondo il formato; la [strategia di conservazione](.claude/templates/doc-ingest/STORAGE.md) distingue originali, memoria, cache e backup.

Quando invece il `.docx` va trasformato in documentazione tecnica navigabile e versionata, e non solo letto a fette, il pacchetto opzionale `docx-to-docs` (vedi `.claude/templates/docx-to-docs/`) automatizza questa direzione: converte il documento in un albero `docs/` con un file per sezione, `README.md` indice generati che linkano ai figli e un hub `DEVELOPMENT.md`, con conversione deterministica e livelli curati (banner LEGACY, redazioni, pulizia `--clean`) che sopravvivono alla rigenerazione. Entrambi i pacchetti si offrono al gate dei pacchetti.

## Igiene del version control e identità git

Prima di considerare sano un repository si verifica che non siano rimasti file indicizzati per errore e soprattutto che non siano mai stati committati segreti, controllando i file tracciati e l'intera storia dei commit. Il riferimento della skill `identita-git`, `.claude/skills/identita-git/RIFERIMENTO.md`, definisce come impostare sempre l'identità git a livello locale di repository, come collegare il remoto tramite l'alias SSH corretto, e come proteggersi dal commit con l'identità sbagliata su una macchina con più profili, con `user.useConfigOnly` e con il blocco `[user]` globale vuoto, che sono le due condizioni di cui la protezione ha bisogno e non una sola.

La convenzione degli alias SSH, ad esempio `github-personal` per l'identità personale e `github-corp` per quella di lavoro, e uno schema riusabile su qualsiasi macchina: si possono adottare gli stessi nomi ovunque. I valori concreti dietro ogni alias, ovvero il percorso della chiave, lo `user.name` e lo `user.email`, sono invece specifici della macchina e si rileggono dal relativo `~/.ssh/config` senza inventarli.

GitHub CLI segue il profilo dichiarato dal progetto tramite [gh-progetto.py](.claude/templates/tools/gh-progetto.py). Il registro privato di macchina associa identità Git locale e alias SSH a un account API verificato; il comando seleziona le credenziali per il solo processo, senza switch globali. Un profilo assente o incoerente ferma l'operazione. Regola e strumento arrivano per allineamento; token e valori concreti restano fuori dal template.

## Sicurezza e permessi

Il file `settings.json` del bundle porta una baseline esplicita di permessi: le operazioni git irreversibili (commit, push, reset, rebase, modifica della config globale), la lettura di file sensibili (`.env`, chiavi SSH, credenziali AWS) e la cancellazione ricorsiva sono negate per default; le operazioni di publish (`npm publish`, `docker push`) richiedono conferma esplicita. La regola `.claude/rules/security-permissions.md` documenta le sei modalità di esecuzione disponibili in Claude Code (default, acceptEdits, plan, dontAsk, auto, bypassPermissions), con i casi d'uso e i rischi di ciascuna, le limitazioni del sandboxing su Windows nativo e WSL2, e le linee guida per `--dangerously-skip-permissions` negli ambienti CI/CD automatizzati.

Le modalità più permissive, auto e bypassPermissions, propagano le loro autorizzazioni anche agli strumenti MCP connessi: un server MCP riceve le stesse autorizzazioni dell'agente che lo ha attivato. Per questo il numero di server connessi va tenuto al minimo (tre-sei al massimo) e si preferisce sempre l'implementazione ufficiale del vendor rispetto a fork community non verificati: un audit pubblico ha trovato problemi nel 66% dei server MCP scansionati.

## Diagrammi e stile della documentazione

I flussi applicativi si rappresentano con mappe versionate sotto `context/diagrams/`, in `.svg` per la versione resa e con il sorgente `.mmd` accanto, con corrispondenza uno a uno tra componenti disegnati e componenti descritti. Lo strumento `templates/tools/render-diagrams.mjs` rende i Mermaid riusando il browser Chromium già installato sul sistema, senza scaricare un browser dedicato. Lo stile della documentazione tecnica e codificato nella regola `.claude/rules/interaction-style.md`: prosa discorsiva, niente elenchi puntati superflui, niente emoji, acronimi spiegati in nota, niente trattini lunghi, e nessun contenuto presentato come fatto se e inferito o non verificato.

## Forma dei file Markdown (md-unwrap)

La stessa regola di stile vincola anche la forma dei sorgenti `.md`: ogni paragrafo sta su una riga sorgente continua, senza a capo manuali a metà frase, perché l'avvolgimento a video è compito dell'editor e non del file. Il beneficio è sui diff, che tornano a segnare esattamente i paragrafi cambiati invece di ri-avvolgere righe che nessuno ha toccato, e sulla ricerca testuale per frase, che con il wrap manuale non trova nulla.

Il pacchetto opzionale `md-unwrap` (vedi `.claude/templates/md-unwrap/`) attua la convenzione meccanicamente con un formatter a diff minimo: unisce le righe di continuazione di paragrafi, voci di elenco e citazioni, e non normalizza nient'altro, lasciando identici marcatori di lista, tabelle, stili di titolo ed escaping. Prima di scrivere un file lo verifica due volte, con un'invariante interna sul flusso dei caratteri e, quando `markdown-it-py` è disponibile, con un oracolo che rende in HTML originale e output e rifiuta la scrittura se il rendering normalizzato cambierebbe. Ha una CLI batch su file, glob e cartelle con `--check` per il gate non distruttivo e `--diff` per l'anteprima, ed è in Python 3 senza dipendenze obbligatorie. L'alternativa esterna `prettier --prose-wrap never` risolve lo stesso problema ma normalizza anche liste, tabelle, titoli ed escaping nello stesso passaggio, il che su documentazione scritta a mano produce un diff in cui la modifica voluta è indistinguibile dal resto: il confronto completo, con i pro e i contro delle due strade, è nel README del pacchetto.

## Igiene dell'auto-memory di Claude Code

Claude Code ha una memoria automatica nativa che, se attiva, scrive file in un magazzino nascosto fuori dal progetto, sotto la home dell'account. Questa memoria non è versionata e resta solo sulla macchina, quindi viola il principio di recuperabilità totale. Il sistema la disattiva per default con `autoMemoryEnabled: false` nel `settings.json`, così che l'unica memoria sia quella versionata sotto `.claude/memory/` e il `_notes/RESUME-PROMPT.md` ignorato. All'avvio di ogni progetto l'agente chiede comunque se lasciarla disattivata oppure attivarla solo per la sessione corrente, con l'impegno a riportarla a disattivata prima di chiudere o cambiare progetto.

Per tenere pulito il magazzino nascosto nel tempo, il bundle fornisce uno strumento di wipe da installare per-account come hook `SessionEnd`, e uno strumento di verifica che controlla che l'account attivo abbia la memoria nativa disattivata e l'hook di wipe installato. Sono in `templates/tools/`, in versione PowerShell per Windows e shell POSIX per Linux. Il wipe preserva i progetti il cui slug corrisponde a uno dei prefissi indicati, la configurazione, il login, le skill e i plugin, e non tocca mai i file dei progetti su disco. L'insieme dei prefissi da preservare dipende dalla macchina, e per questo il template non ne porta uno di default ma un segnaposto che blocca lo script finché qualcuno non lo compila: un default che funziona su una macchina è una trappola su tutte le altre, perché su Linux gli slug derivano dal percorso assoluto e un prefisso pensato per una lettera di disco non corrisponde a niente, l'insieme dei progetti preservati risulta vuoto e il wipe cancellerebbe l'intero magazzino senza segnalare nulla. Lo script si difende con quattro guardie che precedono ogni rimozione, rifiutando di partire se la home dell'account non assomiglia a un magazzino di Claude Code, se i prefissi non sono stati compilati o se nessuno degli slug presenti vi corrisponde, e rimandando il wipe se è ancora aperta un'altra sessione di Claude Code, perché scratchpad e cartelle effimere sono condivisi fra le sessioni, e i prefissi giusti si leggono invece di indovinarli, con un modo di sola lettura che elenca gli slug realmente presenti e un modo a vuoto che mostra le rimozioni senza eseguirle.

## Più account Claude Code e Codex sulla stessa macchina

Il pacchetto opzionale `agenti-terminale` tiene isolate più radici dei due agenti da terminale e le rende ricostruibili da un template dopo una formattazione. Il repository della macchina conserva soltanto i parametri specifici e uno script sottile che chiama il pacchetto: gli strumenti restano nel template. L'installazione prepara le radici e i comandi brevi `claude-account<N>` e `codex-account<N>`; le credenziali richiedono un nuovo login, mentre `Consumo-Agenti.ps1` misura il consumo delle radici presenti.

La pulizia usa meccanismi diversi. Claude Code esegue uno script distribuito in ciascuna radice tramite l'hook `SessionEnd`. Codex si avvia con un wrapper che imposta e verifica `CODEX_HOME`, poi pulisce dopo l'uscita del processo: il suo hook `SessionEnd` esiste, ma non copre `codex exec` e non riesce a rimuovere la sessione ancora aperta che lo invoca. La regola `chiusura-delle-sessioni.md` completa il wipe chiedendo di rimuovere le sessioni davvero concluse. Il dettaglio, incluse le guardie e il ripristino, è nel [README del pacchetto](.claude/templates/agenti-terminale/README.md).

Il registro privato dei progetti MCP della macchina permette anche a una radice nuova di ritrovare le connessioni condivise: gli installatori verificano le definizioni locali e aggiungono a Codex la fiducia per i soli percorsi autorizzati. Nessun token o login viene copiato fra account; dettagli e prove nel README del pacchetto.

Per gli artefatti di consegna, l'agente usa la cartella indicata dall'utente e rimuove le copie intermedie dopo la verifica del risultato. Su Windows la pulizia di fine sessione tratta anche le immagini generate da Codex. Il modo `-SoloTemporanei` ripulisce i residui di Codex e Claude Code conservando lo stato delle conversazioni.

## Windows o Linux

Diverse parti del sistema cambiano a seconda del sistema operativo: il forzare o meno `core.sshCommand` all'OpenSSH di sistema, gli script di setup e build dell'ambiente, gli script di wipe e di verifica dell'account, e la sintassi degli hook. Per questo i due prompt chiedono al punto giusto, in fase di inizializzazione o allineamento, se si sviluppa su Windows o su Linux, e da quel momento usano la variante corretta degli strumenti. Cambia però anche cio che non dipende dal sistema operativo ma dalla singola installazione, cioè gli alias SSH verso GitHub, le chiavi dietro ciascuno e le identità git da abbinarvi: sono scelte di chi ha configurato quella macchina, e il sistema li rileva con `detect-ssh-profiles.py` e poi li chiede, invece di riusare quelli di un'altra installazione. Lo stesso vale per le radici di sviluppo da preservare nel wipe. Gli strumenti che hanno una doppia forma, come il pacchetto LaTeX, gli strumenti di igiene dell'account e `chiudi`, sono forniti sia in PowerShell sia in shell per Linux. Il pacchetto opzionale `agenti-terminale` conserva per ora soltanto gli installatori e launcher PowerShell: la gestione multi-account su Linux resta da portare e provare.

## Screenshot per i passi manuali

Quando uno sviluppo ha parti necessariamente manuali e visive, che l'agente non può osservare da se, l'agente chiede all'utente uno screenshot del punto preciso e lo legge dalla cartella di cattura invece di proseguire per ipotesi. Su Windows lo strumento e Screenpresso, con cartella di default `%USERPROFILE%\Pictures\Screenpresso`, e `tools/latest-screenshot.ps1` individua l'immagine più recente da leggere. La regola completa, con il caso Linux e l'igiene degli screenshot come materiale effimero non versionato, e in `.claude/rules/manual-screenshots.md`.

## Comprensione del codice esistente

Per allineare un progetto che ha già codice, l'agente deve capirne la struttura. Oltre a leggere il codice, può appoggiarsi a un server MCP basato su tree-sitter, `code-context-provider-mcp`, che gira via `npx` senza dipendenze native, con licenza MIT, e restituisce l'albero delle cartelle e i simboli del codice, cioè funzioni, classi, import ed export, per JavaScript, TypeScript e Python. È già configurato in `templates/mcp.json` e viene offerto al gate MCP soprattutto nel prompt di allineamento, dove la struttura non è nota a priori; in un progetto nuovo lo stack è già noto e resta opzionale.

Per una comprensione più olistica, soprattutto di un progetto grande o sconosciuto o di una collezione di documenti, c'è il pacchetto opzionale `graphify`, che costruisce un grafo di conoscenza dell'intero progetto: nodi e relazioni, community tematiche, nodi centrali e connessioni sorprendenti, con visualizzazione interattiva e report di insight. Sul piano concettuale serve a vedere le relazioni che leggendo i file singoli non emergono; sul piano operativo si installa con `uv tool install graphifyy` (oppure `pipx install graphifyy`), si registra con `graphify install` e si lancia con `/graphify .` nella cartella, ottenendo `graph.html`, `GRAPH_REPORT.md` e `graph.json`. Il codice e analizzato localmente via tree-sitter, mentre documenti e PDF passano dall'LLM e consumano token. Complementa `code-context` (simboli precisi del codice) e `knowledge-wiki` (pagine curate): graphify e la mappa delle relazioni, la wiki e la conoscenza sintetizzata.

## Software di cui non si ha il sorgente (rea)

I pacchetti qui sopra danno per scontato di avere il sorgente sotto mano. Il caso opposto capita spesso e finora non era coperto: si vede una funzione dentro un programma che non si possiede, si vuole sapere come è fatta, e di quel programma si ha soltanto il binario, il pacchetto distribuito o la pagina che gira nel browser. Il pacchetto opzionale `rea` copre quel caso dando all'agente degli strumenti invece che delle congetture: apre il bersaglio con un motore di analisi locale e restituisce pseudocodice, simboli, grafo delle chiamate, moduli, rotte e canali fra i processi, con l'evidenza accanto a ogni conclusione e l'elenco di ciò che resta ignoto. Lo strumento è di terzi, un server MCP con la sua riga di comando, e si registra nel client con `npx rea-agents@latest setup --client claude_code`, dove `--dry-run` dichiara il piano prima di scrivere. Quello che il progetto istanzia è la skill `rea-indagine`, ed è lei a rendere lo strumento chiedibile in lingua naturale: le si dice che cosa si vuole capire e di quale programma, e lei apre con cinque domande di autorizzazione che non si saltano, passa poi all'analisi che non esegue il bersaglio, arriva a quella che lo esegue soltanto se la domanda è rimasta aperta, e chiude scrivendo un documento di indagine con le prove accanto a ogni conclusione. Un progetto che installi lo strumento senza la skill ha il mezzo e non ha l'ordine in cui usarlo.

Tre cose vanno sapute prima di adottarlo, e stanno per esteso in `.claude/templates/rea/README.md` e nel suo `RIFERIMENTO-uso.md`, che dal 2026-10-12 porta anche il quadro normativo europeo e italiano con le fonti primarie, cioè la direttiva 2009/24/CE, gli articoli da 64-bis a 64-quater della legge sul diritto d'autore e le tre sentenze della Corte di giustizia che contano. La prima è il perimetro: è il solo pacchetto del catalogo il cui uso legittimo dipende da chi possiede il bersaglio e non da come è configurato il progetto. Le funzionalità di un programma, il suo linguaggio e il formato dei suoi file non sono protetti, quindi riprodurre ciò che fa non è di per sé una violazione; osservare, studiare e provare un programma di cui si ha diritto di usare una copia è consentito e una clausola di licenza che lo vieti è nulla per legge; decompilare invece ha condizioni strette e vincola l'uso di ciò che se ne ricava, ed è per questo che il documento di indagine deve dire da quale delle due strade è arrivata ciascuna informazione. Il permesso di ispezionare un file, in ogni caso, non autorizza di per sé a eseguirlo o a intercettarne il traffico. La seconda è che su Windows la copertura è parziale: applicazioni JavaScript ed Electron, assembly .NET e metadati dei binari Go funzionano senza installare altro, mentre i binari nativi passano solo da Ghidra, in sola lettura e in forma dichiarata sperimentale, e la cattura del comportamento di un processo non è disponibile affatto. La terza è che non è una sandbox, cosa che la sua documentazione dichiara in tre punti distinti: il contenimento di un bersaglio di cui non ci si fida lo mette chi analizza, con una macchina virtuale o un contenitore. Il pacchetto non è stato installato né provato su una macchina di questo sistema: la scheda è ricavata dalla documentazione del progetto.

## Knowledge wiki: accumulare conoscenza nel tempo

Per i progetti dove si accumula conoscenza trasversale (ricerca, studio di un dominio, o le fonti dietro un libro che si sta scrivendo), il pacchetto opzionale `knowledge-wiki` scaffolda una LLM Wiki: una cartella `knowledge/` con le fonti grezze immutabili in `sources/`, le pagine compilate dall'LLM in `wiki/`, e lo schema `WIKI-SCHEMA.md` che governa tipi di pagina, collegamenti e contraddizioni. Il flusso e semplice: metti una fonte in `knowledge/sources/`, invochi la skill `wiki-digest`, e la wiki aggiorna o crea le pagine collegandole al resto, senza che tu colleghi nulla a mano. Si attiva al gate dei pacchetti e non viene proposto se il progetto ha già una propria knowledge base nativa. Il dettaglio e il recap dei comandi sono in `.claude/templates/knowledge-wiki/README.md`.

## Libri come skill (book-to-skill)

Per i progetti con libri o PDF tecnici di riferimento, il pacchetto opzionale `book-to-skill` installa la skill `book-digest`, che trasforma un PDF in una skill-libro densa e interrogabile on-demand: durante il lavoro `/<slug> argomento` restituisce la sintesi del tema senza rileggere il PDF. Le skill-libro nascono dentro il progetto (`.claude/skills/<slug>/`, versionate), perché ogni progetto può avere libri suoi; si possono promuovere al contesto globale di Claude (`~/.claude/skills/`) solo su conferma esplicita e tracciando la scelta. La stessa skill-libro ha un doppio uso: resta una skill che gli agenti consultano (path A), oppure, se il progetto ha `knowledge-wiki`, alimenta la wiki accumulatoria copiando i file capitolo in `knowledge/sources/books/<slug>/` (path B). Dettaglio e comandi in `.claude/templates/book-to-skill/README.md`.


## Uno stratega d'impresa (stratega-impresa)

Per i progetti il cui oggetto è un'impresa, cioè impostarne la strategia, scriverne il piano industriale o il budget, leggerne i numeri o prepararne una trasformazione, il pacchetto opzionale `stratega-impresa` installa sette skill che fanno ragionare l'agente come uno stratega senior. La skill d'ingresso porta un caso dalla diagnosi alle scelte, al piano, all'esecuzione e al controllo, e per una roadmap di trasformazione segue un metodo in sei mosse; a ogni passo carica uno dei sei filoni tematici, cioè scenari e modelli di business, pianificazione strategica, analisi economica e controllo, mercato e vendite, processi e persone, strategia e azione. La teoria viene da un corso executive di strategia e management frequentato dal proprietario del template, distillata in locale, riscritta e anonimizzata: i rimandi alle fonti sono identificativi neutri, e ciò che la skill aggiunge di suo è marcato come tale. Ogni filone ha un file di potenziamento con strumenti open source verificati, tenuti separati dalla teoria. Dettaglio e mappa di istanziazione in `.claude/templates/stratega-impresa/README.md`.
## Bibliografia da libri fisici o scansionati (book-bib-extract)

Per i progetti che costruiscono una bibliografia a partire da libri fisici o scansionati senza DOI, per esempio libri di studio posseduti dall'autore di un manoscritto, il pacchetto opzionale `book-bib-extract` installa una skill che estrae autore, titolo, anno, editore, edizione e ISBN dal frontespizio/colophon di un libro già ingerito da `doc-ingest`, propone una citekey, e aggiorna un registro unificato `_notes/book-bib-registry.json` a tre stati (verificata, da-verificare, scartata) prima di scrivere qualunque voce nel `.bib` reale del progetto, sempre dopo conferma umana esplicita contro il colophon. Copre un vuoto tra `doc-ingest`, che estrae struttura ma non anagrafica, e `academic-researcher`, pensato per paper con DOI verificabili contro database esterni, un metodo non applicabile a un libro senza DOI. Per i PDF scansionati senza testo nativo, dove l'OCR di `doc-ingest` è spesso inaffidabile su scansioni di bassa qualità, il pacchetto standardizza l'estrazione di poche pagine di frontespizio/colophon come immagini PNG (via `pdftoppm`/Poppler) per la verifica visiva diretta, mai un OCR sull'intero corpus. Se il progetto ha anche `book-to-skill` attivo, i due pacchetti condividono lo stesso registro invece di due sistemi di stato paralleli: `book-bib-extract` possiede il campo `bib_status`, `book-digest` possiede `skill_status`. Il dettaglio è in `.claude/templates/book-bib-extract/README.md`.

## Ricerca accademica (academic-researcher)

Per i progetti di ricerca accademica, di tesi, di stato dell'arte tecnico o di benchmark R&D, il pacchetto opzionale `academic-researcher` scaffolda un ambiente di ricerca assistita: scoping del topic, tracciamento delle fonti bibliografiche, sincronizzazione di `research-vault/bibliography.bib` tra Zotero e JabRef, e la Corpus Analysis Suite per un corpus di paper già caricato. La skill `senior-researcher` coordina una ricerca per topic e produce un brief con query, URL accademici e tecnici, matrice dei claim e passaggi verificati; su richiesta prepara anche una trattazione simil accademica con metodo e bibliografia. Include un protocollo per disegnare benchmark e analisi statistiche senza trasferire risultati da altri progetti. Il pacchetto resta distillato dal modulo di ricerca dedicato che si instanzia in `research-vault/reference/`, con integrazioni esterne attribuite nelle skill pertinenti.

Cinque delle nove skill del pacchetto (`corpus-analysis`, `citation-tracker`, `bib-sync`, `research-scoping`, `literature-search`) seguono il modulo di origine o un metodo esterno attribuito; `senior-researcher` aggiunge il workflow tecnico e il protocollo di benchmark, mentre `deep-paper-reading`, `gap-analysis` e `skill-autogen` restano parzialmente stub da calibrare nel progetto. Il gate di avvio e allineamento chiede separatamente se collegare OpenAlex MCP, usare PaperQA2 su un corpus locale e installare Feynman come CLI autonoma. Sono scelte per progetto, indipendenti dall'attivazione di `academic-researcher`; il [runbook operativo](.claude/templates/academic-researcher/INTEGRAZIONI-TOOL.md) descrive configurazione per Claude Code e Codex, prerequisiti e verifica. `zotero-mcp`, `academix`, `semantic-scholar-mcp`, `refchecker-mcp`, `arxiv-cli` e GROBID restano altre opzioni nel catalogo. Gli output Feynman diventano candidati da controllare su fonti primarie; il [pilota e le fonti della ricognizione](.claude/templates/academic-researcher/RICOGNIZIONE-FEYNMAN.md) spiegano il limite. Il dettaglio del pacchetto è in [.claude/templates/academic-researcher/README.md](.claude/templates/academic-researcher/README.md).

## Ricerca fondata su fonti proprie (notebooklm-bridge)

Per i progetti che ragionano o scrivono a partire da un corpus di fonti proprie dell'utente, il pacchetto opzionale `notebooklm-bridge` scaffolda il metodo di ricerca fondata che accoppia NotebookLM come motore di recupero ancorato alle fonti e Claude come motore di ragionamento e scrittura, nel loop a quattro passi degli screenshot di origine: NotebookLM sintetizza le fonti con citazioni, Claude ragiona sulla sintesi confrontando angolazioni e cercando contraddizioni, rimanda a NotebookLM cio che va verificato contro le citazioni, e infine scrive la versione finale. Il pacchetto è costruito tassativamente attorno al piano gratuito di NotebookLM, accessibile solo da browser: non usa e non propone l'API Enterprise a pagamento, che sarebbe l'unico endpoint ufficiale ma richiede credenziali aziendali e un progetto Google Cloud a pagamento.

Il valore sta all'incrocio dei due assi, risparmio di token e ricerca, serviti dallo stesso meccanismo: il corpus resta dentro NotebookLM, fuori dalla finestra di contesto di Claude, e in conversazione entra solo la sintesi densa e citata, poche migliaia di token invece del corpus intero. È la stessa disclosure progressiva del pacchetto `doc-ingest`, con il Livello 1 prodotto da un motore di recupero esterno che ancora ogni affermazione a una fonte. L'accesso è solo manuale: l'utente carica le fonti e incolla la sintesi a Claude, che non pilota NotebookLM. Dal 2026-10-21 l'utente lo apre in una finestra privata del browser, così che il login Google e la sessione non restino salvati, e ciò che ne torna si usa solo nel progetto; l'agente di ogni progetto propone da sé il passaggio a NotebookLM quando un'analisi deve ragionare su un corpus troppo grande per il contesto, come prescrive la regola sulla token economy. Il modo assistito, che pilotava il browser con un server MCP della community poi archiviato, è stato tolto, e tornerebbe solo come fork proprio, locale e senza profilo persistito. Prima del loop, lo strumento `tools/notebooklm-check.ps1` (o `.sh`) verifica quali account Google e quali browser sono disponibili per NotebookLM su questa macchina, e poiché lo stato di login non è accertabile dall'esterno del browser, la conferma finale è uno screenshot di `notebooklm.google.com` loggato, letto secondo la regola degli screenshot. Il dettaglio completo, coi crediti e la mappa di istanziazione, è in `.claude/templates/notebooklm-bridge/README.md`. Deriva da screenshot di un metodo pubblico condiviso dall'utente, non ancora validato su un progetto reale.

## Apprendimento guidato (learning-agent)

Per i progetti il cui scopo dichiarato e apprendere un topic specifico, per esempio un linguaggio di programmazione o una lingua straniera, invece di sviluppare un prodotto, il pacchetto opzionale `learning-agent` scaffolda un tutor completo: tre subagent, `tutor` che orchestra la sessione e decide se e il momento di una nuova unita o di un ripasso, `kb-retriever` che è l'unico autorizzato a interrogare la knowledge base dei file dell'utente e ritorna solo estratti minimi con riferimento, `examiner` che genera domande di richiamo attivo e valuta le risposte prima di dare feedback; tre skill, `build-roadmap` per l'onboarding del profilo e la costruzione della roadmap, `learn-topic` per erogare la prossima unita, `review-session` per il ripasso; e tre comandi, `/profile`, `/learn` e `/review`. La pedagogia cambia per categoria del topic, lingua straniera, linguaggio di programmazione o materia concettuale, e si adatta su base opt-in a un profilo cognitivo dichiarato dal learner, ADHD, spettro autistico o dislessia, come adattamento didattico e non come indicazione clinica. Il pacchetto scaffolda solo il livello di orchestrazione: la knowledge base e lo spaced repetition restano server MCP esterni scelti al gate, rispettivamente `knowledge-mcp` (RAG ibrido vettoriale più grafo via LightRAG) e `anki-mcp` (proxy locale verso AnkiConnect), nessuno dei due obbligatorio per partire. Il pacchetto deriva da una ricerca dell'utente di luglio 2026, non da un modulo già rodato su un progetto reale: il dettaglio completo, con la distinzione tra cio che è già operativo e cio che va calibrato alla prima attivazione, e in `.claude/templates/learning-agent/README.md`.

## Comprensione guidata di un progetto finito (codebase-learning)

Per i progetti dichiarati finiti o quasi finiti di sviluppare, dove lo scopo della sessione è capire l'architettura invece di continuare a modificarla, il pacchetto opzionale `codebase-learning` scaffolda un comando `/learn-repo` che accompagna l'utente in cinque fasi fisse, panoramica dello stack, astrazioni centrali, flussi end-to-end, design pattern e principi effettivamente usati, idiomi dello stack confrontati con le best practice della versione in uso, fermandosi dopo ognuna con due domande di verifica prima di procedere. Il subagent dedicato `code-tutor` esegue l'esplorazione al posto della sessione principale e non enuncia mai un'affermazione tecnica senza uno snippet reale con path e riga a sostegno, appoggiandosi ai tool semantici connessi invece che a grep a tappeto. È distinto da `learning-agent`: quest'ultimo insegna un topic esterno alla repository da una knowledge base personale con spaced repetition, mentre `codebase-learning` insegna la repository stessa, senza knowledge base esterna, e i due pacchetti possono coesistere senza sovrapporsi. Il pacchetto non installa da solo alcun MCP: al gate si sceglie se collegare `serena` (grafo semantico via language server, per repo dove la ricerca testuale non basta più) e `repomix` (snapshot consolidato iniziale), riusando per il resto le righe di catalogo già esistenti `code-context`, `codebase-memory-mcp`, `graphify` e `context7`; `deepwiki-mcp` e `deepwiki-skill` completano lo stack per generare Q&A e documentazione con citazioni a riga, il primo solo su repository effettivamente pubbliche. Deriva da un handoff di ricerca dell'utente di luglio 2026, non ancora validato su un progetto reale: il dettaglio completo e in `.claude/templates/codebase-learning/README.md`.

## Riferimento delle opzioni di Claude Code (claude-code-handoff)

Per tenere dentro il progetto un riferimento esaustivo e sempre allineato delle capacità dello strumento, il pacchetto opzionale `claude-code-handoff` installa un documento di handoff distillato dalla guida community `Cranot/claude-code-guide` e dalle docs ufficiali: flag CLI, comandi di sessione, modalità di permesso, MCP, skills, subagent, agent teams e hooks, con marcatori di provenienza e puntatori alle regole del sistema nei punti di contatto, perché in caso di divergenza vincono sempre le regole. Il meccanismo di allineamento è a tre livelli: il documento distillato tracciato in `.claude/context/claude-code-handoff.md`, la fonte grezza scaricata in `_notes/upstream/` ignorata, e lo stato `.claude/handoff-state.json` tracciato con la versione upstream. Lo script `tools/update-handoff.ps1`/`.sh` confronta le versioni a costo zero, scarica la guida quando cambia e ri-distilla il documento via `claude -p`; in sessione lo stesso lavoro lo fa il comando `/refresh-handoff`, e un workflow GitHub Actions opzionale apre una pull request quando la fonte cambia. Un punto di onestà verificato sul campo: l'auto-aggiornamento upstream è reale (commit automatici a cadenza di circa due giorni) ma può fermarsi, ed è già successo; per questo gli script rilevano anche lo stallo della fonte e avvisano quando la guida stessa è vecchia, invece di dichiarare un falso allineamento. Il dettaglio è in `.claude/templates/claude-code-handoff/README.md`.

## Profili di stack (stack-profiles)

Il pacchetto opzionale `stack-profiles` fornisce profili di regole già scritti per gli stack ricorrenti, TypeScript/Node con server MCP, Python, React, n8n, più un profilo generico come fallback esplicito: convenzioni di stile, comandi tipici e controlli pre-commit, istanziati come regola modulare `.claude/rules/stack-profile.md` quando il gate riconosce lo stack dai manifest del progetto. Il profilo è normativo e complementare alla scheda descrittiva `STACK.md`: la scheda descrive lo stack che il progetto ha, il profilo prescrive le convenzioni con cui si scrive il codice di quello stack, e il file istanziato si personalizza col progetto man mano che le convenzioni reali emergono. Il dettaglio è in `.claude/templates/stack-profiles/README.md`.

## Hook pronti all'uso (hooks-starter)

Il pacchetto opzionale `hooks-starter` fornisce sette hook in doppia forma PowerShell e shell POSIX, mai attivi dopo l'istanziazione. `apertura-sessione` confronta l'impronta registrata da `chiusura-sessione` con lo stato corrente e segnala quando invocare `sync-context`; `session-context` mostra branch, commit, modifiche e punto di ripresa. `md-unwrap-auto` applica la convenzione Markdown dopo una scrittura e `pre-commit-checks` esegue i controlli prima di un commit dell'agente. `protect-sensitive-files` difende i percorsi sensibili e `secret-scan` controlla il diff in stage; nella baseline il commit dell'agente è già negato, quindi quest'ultimo resta una difesa ulteriore per i progetti che cambiano quel permesso. L'attivazione richiede di copiare nel `settings.json` del progetto i soli blocchi voluti dal frammento della propria piattaforma. Il dettaglio è in `.claude/templates/hooks-starter/README.md`.

## Skill di sviluppo (dev-skills)

Il pacchetto opzionale `dev-skills` porta quattro skill di sviluppo da scegliere una per una al gate: `test-generator`, che genera test rilevando framework e pattern già presenti nel progetto invece di imporne di propri; `mcp-tool-scaffold`, che scaffolda tool di server MCP con contratto esplicito, validazione degli input e description scritte per il modello che le legge; e le due varianti di progetto `code-review` e `security-review`, che duplicano deliberatamente le skill native omonime di Claude Code e gli agenti del pacchetto `subagent-template`, e si propongono solo dichiarando questa sovrapposizione: restano utili quando si vuole un processo di revisione personalizzato e versionato col repository, indipendente dalla versione della CLI di chi clona. Il dettaglio, con la nota sul naming che mette in ombra le skill native, è in `.claude/templates/dev-skills/README.md`.

## Automazione headless e su schedulazione (automation-starter)

Il pacchetto opzionale `automation-starter`, separato e alternativo a `claude-code-handoff`, copre i livelli headless e su schedulazione di Claude Code restando dentro l'uso incluso nei piani Team o Max, mai dietro una chiave `ANTHROPIC_API_KEY` a fatturazione a consumo. Offre tre vie: uno script locale `headless-run.ps1`/`.sh` che invoca `claude -p` autenticato dal login interattivo già fatto (`claude login`), utile per una corsa singola o registrata nel pianificatore di sistema (Task Scheduler su Windows, cron su Linux/macOS); un workflow GitHub Actions opzionale `automation-routine.yml`, autenticato con un token di abbonamento generato da `claude setup-token` invece che da una chiave API, per i progetti che vogliono la routine senza tenere una macchina accesa; e la terza via nativa, la skill `/schedule` già del prodotto, senza alcuna istanziazione nel repository. Lo script locale si rifiuta di girare se rileva `ANTHROPIC_API_KEY` nell'ambiente, e il default resta `--permission-mode plan`, sola lettura, per non scrivere modifiche senza una scelta esplicita. Il dettaglio completo, con l'onestà dichiarata sui limiti di quota della terza via non ancora verificati, è in `.claude/templates/automation-starter/README.md`.

## Agenti di progetto

I subagent sono agenti con una persona specializzata, un system prompt focalizzato e un insieme ristretto di strumenti. Si definiscono come file Markdown in `.claude/agents/` del progetto, con un frontmatter YAML che specifica nome, modello e tool disponibili, e lavorano in un contesto isolato rispetto all'agente principale, riportando solo il risultato finale. Il bundle include quattro definizioni di agente pronte all'uso sotto `templates/agents/`, da scegliere una per una: `code-reviewer`, che esamina struttura, gestione degli errori e sicurezza del codice classificando i finding per severità (CRITICAL / HIGH / MEDIUM / LOW) e concludendo con APPROVE, REQUEST_CHANGES o NEEDS_DISCUSSION; `security-auditor`, che conduce un audit sistematico per autenticazione, autorizzazione, validazione degli input, esposizione di dati, dipendenze con CVE note e segreti hardcoded; `debugger`, che investiga un bug con metodo, contesto, ipotesi ordinate, verifica mirata, root cause e fix a blast radius minimo, senza applicare nulla senza conferma; ed `explorer`, che mappa il codebase in sola lettura partendo dalle schede di contesto e restituisce una sintesi con citazioni a file e riga, dichiarando al gate che duplica in parte l'agente nativo Explore, rispetto al quale la variante di progetto è versionata e conosce il sistema di memoria. Tutti operano esclusivamente in lettura sul repository e si copiano in `.claude/agents/` del progetto al momento dell'attivazione del pacchetto `subagent-template`.

## Catalogo di subagent community (agent-catalog)

Per il caso complementare a `subagent-template`, quando serve un subagent iper-specifico per uno stack o un tool preciso invece di uno dei quattro ruoli generici, il pacchetto opzionale `agent-catalog` installa un meccanismo per pescarne uno alla volta da fonti community che li distribuiscono come semplici file Markdown senza un manifest di plugin installabile. La fonte integrata come "flat" e fetchable è `0xfurai/claude-code-subagents`, 138 agenti "expert" per singolo stack o framework (react-expert, python-expert, prisma-expert e così via); tre comandi, `/list-community-agents`, `/fetch-community-agent` e `/check-agent-sources`, e i rispettivi script dual-OS elencano gli agenti disponibili, ne scaricano uno specifico dentro `.claude/agents/` registrandone la provenienza, e controllano se la fonte ha ricevuto nuovi commit dall'ultima verifica, sulla stessa strategia a costo zero (confronto di uno sha di commit, nessun consumo token) già usata da `claude-code-handoff`. L'indice curato `hesreallyhim/awesome-claude-code` è tracciato come fonte "meta" solo per sapere quando vale la pena riaprirlo e cercare fonti nuove, senza essere esso stesso elencabile.

Due fonti popolari e comparabili per qualità, `wshobson/agents` (202 agent al 2026-10-20) e `VoltAgent/awesome-claude-code-subagents` (163 agent al 2026-10-21), non sono integrate in questo pacchetto perché offrono già un proprio plugin marketplace nativo Claude Code: per queste il meccanismo corretto è `/plugin marketplace add`, non un fetch grezzo che duplicherebbe una funzionalità della piattaforma. Le due righe di catalogo corrispondenti, `wshobson-agents` e `voltagent-subagents`, vivono come voci a sé in `PACKAGES.md`, sul modello già usato da `code-simplifier` e `ponytail`. Il dettaglio completo, con la valutazione delle altre collezioni community esaminate e scartate con la relativa motivazione, è in `.claude/templates/agent-catalog/README.md`.

## Lavori estesi a lotti (lavoro-a-lotti)

Il pacchetto opzionale `lavoro-a-lotti` serve quando il lavoro su un corpus supera la finestra di una sessione: prepara un registro JSONL locale e riprendibile, una regola per distribuire il lavoro fra agenti con quote indipendenti e un controllo che verifica gli artefatti prodotti invece di fidarsi dello stato dichiarato. Prima di adottarlo si stima il prodotto fra numero di elementi e costo per elemento, si cerca la parte risolvibile senza un modello e si verifica che ogni elemento produca un artefatto controllabile. Lo strumento non avvia agenti: definisce il contratto con cui interrompere e riprendere una mappatura prima dell'aggregazione finale. Il dettaglio è nel [README del pacchetto](.claude/templates/lavoro-a-lotti/README.md).

## Instradamento automatico dei modelli (instradamento-modelli)

Il pacchetto opzionale `instradamento-modelli` è una mod di Claude Code, cioè un plugin fatto di gestori di eventi che il programma chiama dentro il proprio processo, e serve a rendere meccanica una regola che il sistema conosceva già ma affidava alla memoria di chi lavora: il modello si sceglie dal compito, e un compito che consuma molti token senza richiedere giudizio fine va al modello più economico che lo sa fare. Quando un subagent sta per partire, un hook ne riscrive il modello secondo una tabella che associa il tipo di agente a un modello e a uno sforzo di ragionamento; un secondo hook applica quello sforzo alle sole richieste di quel subagent e somma i token di ogni richiesta separandoli per modello, distinguendo ingresso, uscita, cache letta e cache scritta.

La configurazione è per account, che è la ragione per cui la mod non si copia dentro le radici ma vi si registra: il codice resta nel template, mentre ogni radice di account tiene il proprio `instradamento-modelli.json`, con una sovrascrittura facoltativa per progetto. Due account della stessa macchina possono quindi avere politiche diverse. Il modo predefinito non instrada niente e si limita a dichiarare in trascrizione che cosa instraderebbe, perché la prima regola del settore è misurare la linea di partenza prima di spostare il traffico; il comando `/instradamento` mostra tabella, conteggi e nomi di agente che la sessione non ha mai offerto, che è il modo in cui un refuso nella tabella smette di essere un risparmio che non arriva. E poiché un modo che non fa niente è un modo che si dimentica, la mod conta le occasioni mancate e, superata una soglia, ricorda da sé all'avvio di una sessione che sta misurando e non instradando, nominando il file da cambiare.

Due cose che il pacchetto non è, e vale dirle perché la confusione costa. Non riduce i token, riduce il costo dei token: la misura a coppia sullo stesso mandato dà token uguali entro il tre per cento e un costo di listino circa cinquanta volte minore. Quanto valga dipende quindi da come si paga, e la distinzione è nel README del pacchetto: su un account a consumo il risparmio è diretto, su un abbonamento i limiti di sessione e settimanale sono condivisi fra i modelli e non si allargano instradando, mentre i limiti per famiglia di Opus e di Sonnet sì, perché un subagent mandato su Haiku non li consuma. E non è un gateway: resta dentro l'abbonamento e dentro i modelli Anthropic, mentre il collegamento a modelli di terze parti resta un lavoro a sé, con i suoi vincoli sulla fatturazione e sui dati. Il dettaglio, compreso il perimetro di ciò che la mod tocca e il modo di ispezionarlo con `claude plugin validate`, è nel [README del pacchetto](.claude/templates/instradamento-modelli/README.md).

## Fonti che vivono in canali e catene di discussioni (community-sources)

Per certe tecniche, in certi domini, la sola documentazione esistente vive dentro un canale di conversazione di una community o dentro una catena di discussioni pubbliche che si citano a vicenda. Non è materiale che il crawler del modello raggiunga, e la norma `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md` lo registra come tale: il pacchetto `community-sources` è lo strumento, la regola è il criterio con cui si decide quale via usare.

Contiene sei programmi, tre che recuperano e tre che riducono, e la distinzione conta perché un recupero senza riduzione produce materiale che nessuno legge. Recuperano `fetch-discord.py`, che legge un canale attraverso un bot account ufficiale tenendo un cursore fra una corsa e l'altra, `export-discord.py`, che orchestra un esportatore di terze parti su un insieme di canali scelti e motivati, e `fetch-reddit.py`, che attraversa il grafo dei rinvii a partire da un post e ne produce una copia leggibile con la mappa di chi cita che cosa. Riducono `read-chat-export.py`, che trasforma l'export in JSON di un canale, Discord o Telegram, in Markdown filtrato per parola chiave e per data, `vtt-to-text.py`, che ricostruisce il parlato di un video dai sottotitoli a scorrimento togliendo la duplicazione che li rende tre volte più lunghi del parlato, e `censimento-fonti.py`, che prende una corsa del lettore di Reddit e ne fa un elenco di fonti distinte raggruppate per argomento, con le righe pronte per il registro delle fonti del progetto.

Il lettore di Reddit porta tre correzioni tornate da un progetto reale, e tutte e tre hanno la stessa forma, cioè un difetto che non si manifesta come errore ma come una fonte in meno: un archivio di radici dei certificati aggiornato, perché una radice scaduta nell'archivio di sistema rendeva irraggiungibili siti in piedi e con essi centotrenta nodi di una corsa; la distinzione fra un divieto scritto in `robots.txt` e un `robots.txt` che non risponde, perché il secondo è una proprietà dell'istante e trattarlo come il primo trasforma un guasto di minuti in una esclusione permanente; e la quarta forma in cui un collegamento compare in una pagina, la cui assenza non si vedeva perché il conteggio restava plausibile. Il collaudo è di centodieci controlli contro un trasporto finto, senza rete.

## Voce e trascrizione in locale (voicestudio)

La trascrizione parte dal tool locale già installato sulla macchina, comune ai progetti aziendali e privati; gli adattatori possono riusarne CLI e moduli, mantenendo dati e risultati separati per progetto. La norma condivisa è in [fonti-non-recuperabili](.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md#trascrizione-locale-strumento-comune-e-dati-separati); VoiceStudio resta un’alternativa quando quella capacità manca.

La regola sulle fonti dice che per un video la forma utile non è il video ma la sua trascrizione, e indica due vie: i sottotitoli automatici dove esistono, e il riconoscimento vocale dove non esistono. Della prima il sistema aveva già lo strumento; della seconda aveva soltanto la frase "costa molto più tempo", che è il modo in cui una prescrizione diventa una fonte catalogata come non letta. Il pacchetto `voicestudio` chiude quella seconda via appoggiandosi a VoiceStudio, applicazione esterna che gira sulla macchina, non manda l'audio a nessun servizio e non richiede un account.

Lo strumento istanziato prende un file audio o video, ne ottiene il testo dal servizio locale e lo scrive sotto `_notes/fonti/` con la convenzione di nome che la regola prescrive, mettendo davanti al testo la provenienza: da dove viene il file, quale servizio e quale modello lo hanno trascritto, e la dichiarazione esplicita che si tratta di testo prodotto da riconoscimento vocale e non riletto. Quest'ultima riga non è cautela formale: i nomi propri e i numeri sono esattamente ciò che il riconoscimento sbaglia, e sono esattamente ciò per cui si cita una fonte tecnica. Il pacchetto copre anche il caso opposto, cioè la produzione di audio, audiolibri, doppiaggio e dettatura, e per chi ne ha bisogno documenta il server MCP del servizio con l'unica sua impostazione che non è un dettaglio, cioè quella che tiene l'audio generato fuori dal contesto scrivendolo su disco invece di restituirlo codificato dentro la risposta.

## Grafica, video e documenti pilotati dall'agente (craft-apps)

Fra i risultati di molti progetti c'è qualcosa che si produce aprendo a mano un programma che l'agente non vede: un'animazione da correggere fotogramma per fotogramma, una figura da impaginare, un corpus di PDF da cui estrarre e oscurare testo. Il pacchetto `craft-apps` collega all'agente la suite Craft di ArtCraft, dodici applicazioni desktop open source scritte in Rust che rifanno Photoshop, Illustrator, Premiere, Lightroom, Acrobat, After Effects, InDesign, Word, Pro Tools, PowerPoint, AutoCAD ed Excel, e che espongono ciascuna lo stesso registro di comandi del proprio menu per tre vie: una riga di comando, un canale JSON verso l'applicazione aperta e un server MCP. Apre il settore "Artefatti visivi e documentali" del catalogo, l'undicesimo.

Tre misure prese sui binari installati, e non sulla documentazione, decidono come il pacchetto va usato. La prima è il costo di contesto: un solo server collegato per intero vale fra 4 800 e 33 800 token a sessione, prima del primo messaggio, quindi un server si collega per il lavoro che lo richiede e si toglie dopo, dove esiste un modo compatto lo si usa, e un lavoro a passo unico passa dalla riga di comando, che non costa contesto. La seconda è il confinamento: quattro applicazioni accettano di limitare l'accesso ai file a cartelle dichiarate, e una prova dal vivo mostra che il limite è imposto sul disco e non solo nella risposta, al prezzo che lo scripting viene negato del tutto mentre è attivo. La terza riguarda dove finiscono i dati, che è la domanda con due risposte che nessuno configura: l'autosalvataggio scrive copie del progetto in una cartella dei dati applicativi, fuori da ogni radice e fuori da ogni repository, e una cache tiene i fotogrammi renderizzati di ciò che si è aperto. Prima di puntare questi strumenti a una cartella dell'utente vale quindi la regola sui documenti personali.

Gli strumenti istanziati fanno le tre cose che a mano si sbagliano. Scaricano e aggiornano le applicazioni verificando l'impronta SHA-256 pubblicata dal rilascio, parlando solo con GitHub e non con il servizio del fornitore che il launcher ufficiale interroga; su Windows e su Linux il canale predefinito non chiede privilegi di amministratore, e il comando elevato, dove serve, viene stampato invece che eseguito. Generano il collegamento MCP interrogando il binario installato invece di una tabella scritta a mano, perché la suite pubblica un rilascio ogni uno o due giorni e una tabella invecchia prima di essere letta. E rileggono un collegamento già scritto per dire che cosa vi è rimasto scoperto, che è il modo in cui l'autosalvataggio dimenticato in una configurazione reale è stato trovato. Il dettaglio, con le misure e il loro perimetro, è in [.claude/templates/craft-apps/README.md](.claude/templates/craft-apps/README.md).

## I due cataloghi esterni di skill (scientific-skills, matt-pocock-skills)

Esistono raccolte di skill pubblicate da terzi troppo grandi o troppo curate perché valga la pena riscriverle, e per entrambe il sistema fa la stessa cosa: non le vendora e non le installa, ne produce la mappa che manca a monte. Il valore di un pacchetto, in questi casi, non è il contenuto ma la scelta.

`scientific-skills` dà accesso alle centosessantasei skill scientifiche di `K-Dense-AI/scientific-agent-skills`, che coprono bioinformatica, chemoinformatica, ricerca clinica, imaging, materiali, fisica, geospaziale e comunicazione scientifica, con oltre cento basi di dati. L'installazione la fa già `gh skill install`, una skill per volta e con la possibilità di bloccare una versione, quindi il pacchetto non la duplica: genera la tabella che serve a decidere quale prendere, con per ciascuna l'autore, la licenza, se porti programmi eseguibili, e se un pacchetto di questo catalogo copra già quel terreno. Sono i tre criteri che l'avviso di sicurezza della raccolta stessa chiede di guardare, ed è la prima volta che qualcuno li mette in una tabella: sull'istanza letta, centosei skill su centosessantasei portano codice eseguibile, trenta non sono della casa che mantiene la raccolta, e cinque hanno licenza proprietaria dentro un repository che si presenta come MIT.

`matt-pocock-skills` fa lo stesso lavoro su una raccolta più piccola e di natura diversa, le trentasette skill di ingegneria di `mattpocock/skills`. Qui la mappa è fra quelle skill e ciò che questo sistema già ha, ed è divisa in tre gruppi: quelle che coprono un buco reale, prima fra tutte la sessione di interrogazione che fa emergere ciò che non è stato deciso, di cui il sistema non ha alcun equivalente perché ha molte regole su come scrivere le decisioni prese e nessuna su come farle emergere; quelle che duplicano una capacità esistente e vanno prese solo scegliendo quale delle due resti in uso; e quelle che vanno adattate, perché scrivono in file che qui hanno un altro nome e un altro ruolo, e installarle senza toccarle produce due memorie parallele che divergono in silenzio.

Una terza raccolta fa eccezione alla regola, e la ragione è la frequenza con cui cambia. `grc-skills` porta le skill di conformità di `Sushegaad/Claude-Skills-Governance-Risk-and-Compliance`, che si aggiornano ogni mese per seguire le norme: rimandare a monte lascerebbe a ogni progetto il compito di accorgersi della release, quindi il template ne tiene nove in copia bloccata, la ricopia quando `fonti-a-monte.py` segnala la release nuova, e l'allineamento la porta nei progetti che le hanno istanziate.

## Ripresa di una sessione dopo una caduta

Claude Code e Codex seguono la stessa skill canonica di ripresa; in Codex CLI il richiamo esplicito è `$riprendi` o `/skills`, mentre `AGENTS.md` ne prescrive la lettura anche senza un comando del client. Il ponte richiede tutte le regole istanziate applicabili, comprese quelle dei pacchetti. Le ancore delle schede devono essere antenate di `HEAD`: l'esistenza di un oggetto Git dopo una riscrittura della storia non basta, e i controlli riconoscono anche il campo storico `last-verified`.

La propagazione dei modelli e l'istanziazione dei pacchetti hanno riscontri separati: [il contratto e i limiti](docs/parita-e-istanze-pacchetti.md) descrivono il registro delle scelte, il ripristino dei file adottati mancanti e il controllo della configurazione. Ricevere `.claude/templates/anonymization/` non equivale ad avere un controllo attivo nel progetto. La chiusura verifica inoltre il perimetro preparato e uno snapshot dei file, preserva uno stage preesistente e richiede una conferma aggiuntiva per più aree o molti file. Le eccezioni dell'anonimizzazione legano categoria, percorso e riga intera; il collaudo usa il consumatore e la selezione Git effettivi. Configurare il tutor prepara una capacità che si avvia su richiesta di apprendimento, mantenendo l'attività di sviluppo corrente.

La procedura di ripresa del sistema parte da `_notes/RESUME-PROMPT.md` e presuppone una cosa che non sempre è vera: che la sessione precedente sia arrivata alla fine. Una sessione che cade a metà, per un crash o perché la finestra è stata chiusa, lascia il progetto in uno stato che quel file non descrive. Il danno non è la perdita del lavoro, che sta su disco e in git: è che la sessione nuova prenda quella fotografia vecchia per il presente e vi costruisca sopra, e nessuno se ne accorga, perché un file di ripresa non aggiornato ha esattamente lo stesso aspetto di uno aggiornato.

Lo strumento `tools/verifica-ripresa.py` rende meccanica la distinzione. A fine sessione registra nel file di ripresa una impronta, cioè il commit e la forma esatta dell'albero di lavoro in quel momento; alla riapertura la confronta con lo stato reale e dice che cosa diverge, in ordine di quanto conta: i commit comparsi dopo l'ultima registrazione con il loro messaggio, perché sono il lavoro che una sessione ha prodotto senza chiudersi; i file che quella sessione stava toccando; i documenti di memoria che dichiarano un commit più vecchio di HEAD; e le schede di contesto ancorate a un commit che nel repository non esiste più. Si appoggia a git e non ai tempi di modifica dei file, che sopravvivono male a un clone e su una macchina con l'orologio storto mentono senza dirlo.

La chiusura sta in un comando solo, `tools/chiudi-sessione.ps1` con la variante `.sh`, che l'utente lancia dal proprio terminale dopo aver chiuso Claude. Su Windows `Installa-Comandi.ps1` installa `chiudi` nel profilo PowerShell; su Linux e macOS `bash .claude/templates/tools/installa-chiudi.sh` installa la stessa funzione nel profilo Bash o Zsh, con ricerca dinamica dello script nel repository corrente. Esegue i controlli istanziati nel progetto e si ferma prima del commit se uno fallisce; prende il messaggio che l'agente ha preparato in `_notes/COMMIT-MSG.txt` e chiede conferma prima di committare e pushare; registra l'impronta solo dopo aver verificato sul remoto `origin` che il commit sia arrivato al ramo corrente; ed esegue il wipe degli account quando nessuna sessione Claude Code è ancora aperta. Commit e push restano un gesto dell'utente, perché lo script lo lancia l'utente e il commit parte solo dopo la sua conferma.

La skill `riprendi` è la procedura che ne interpreta l'esito, e la sua regola è che una divergenza si riporta all'utente prima di qualunque altra cosa, perché solo l'utente sa che cosa stava facendo: un file rimasto a metà può essere un lavoro da riprendere o uno da buttare, e la differenza non si legge dal contenuto. Lo strumento dichiara anche ciò che non può sapere, ed è la parte onesta: non sa se il lavoro fatto fosse giusto, e soprattutto non sa se una decisione presa a voce sia stata scritta, che è il buco che la regola `chat-non-e-memoria.md` previene a monte invece di rilevare a valle.

## Separazione fra test e produzione

Il template non impone un modo di separare test e produzione: lo fa scegliere e lo fa capire. All'inizializzazione e a ogni tornata di allineamento la skill `separazione-ambienti` conduce un gate: dichiara prima i fatti che osserva nel repository e, su richiesta, sulla macchina di esercizio, cioè dove gira la produzione, file di composizione, configurazioni del reverse proxy, pipeline, file d'esempio delle variabili e branch remote; pone soltanto le domande a cui i fatti non rispondono; e per ogni asse propone una forma spiegando che cosa significa sceglierla invece dell'alternativa più vicina, che cosa richiede, che cosa costa e come fallisce, con le fonti. In un progetto esistente il modello c'è quasi sempre già, anche se nessuno l'ha scritto, e il gate lo riconosce e lo documenta invece di sostituirlo. L'esito va nella sezione "Modello di separazione" di `context/deployment.md`, con lo stato in esercizio o previsto di ogni ambiente e i rischi da presidiare, e come ADR in `memory/decisions.md`; guida e registro delle fonti si istanziano nel progetto sotto `docs/separazione-ambienti/`.

La scelta si divide in quattro assi indipendenti, perché confonderli è l'errore più comune. L'asse R dice dove girano gli ambienti: solo produzione con backup e istantanee per un'applicazione di terze parti, gemelli sulla stessa macchina dietro il reverse proxy, stack di container isolati sulla stessa macchina sempre accesi con una composizione parametrizzata oppure accesi a richiesta, macchina di staging separata con produzione immutabile da immagini, progetti gemelli su una piattaforma gestita con emulatori e anteprime per richiesta di modifica. L'asse P dice come passa il codice: una branch stabile con rami brevi e richieste di modifica, una branch di staging condivisa, una branch per ambiente, che la letteratura chiama un anti-pattern e che il template documenta solo dove esiste, e il trunk-based development con interruttori di funzionalità, non ancora osservato nei progetti. L'asse D dice da dove vengono i dati di prova: vuoti o con un seme, propri dell'ambiente di sviluppo con promozione controllata, copia della produzione resa innocua, istantanea su richiesta. L'asse L dice come stanno i sorgenti sulla macchina di chi sviluppa: un albero solo, più alberi di lavoro con `git worktree`, cloni indipendenti per ambiente.

Tre oggetti tengono la capacità, ciascuno con un ruolo. La norma `.claude/skills/separazione-ambienti/RIFERIMENTO.md` è la norma breve: il catalogo, sei rischi trasversali osservati su modelli diversi, primo fra tutti l'ambiente di prova esposto alla rete accanto alla produzione trovato su quattro macchine, e il gate. La skill `.claude/skills/separazione-ambienti/` è la procedura dell'interazione. Il pacchetto `.claude/templates/separazione-ambienti/` è la conoscenza: `GUIDA.md` descrive ogni forma con gli stessi campi, così che due forme si confrontino campo per campo, con estratti annotati e con le pratiche trasversali che correggono i rischi senza cambiare forma, cioè costruire una volta e promuovere lo stesso artefatto, configurazione separata dal codice, parità fra ambienti, ambienti effimeri completi, rilasci blu e verde, canarini e al buio, migrazioni in due tempi, infrastruttura dichiarata e segreti per ambiente; `FONTI.md` registra i nove casi osservati, descritti per archetipo, e trentasette fonti pubblicate lette il 2026-09-23, ciascuna con indirizzo, data dichiarata, licenza, stato di lettura, citazioni letterali e punti del template in cui è usata; `esempi/` contiene due composizioni verificate con `docker compose config`, il modello delle variabili per ambiente e lo scheletro dell'ADR. Le pratiche raccomandate dalla letteratura e non ancora viste in un progetto sono dichiarate come tali, e passano fra le osservate quando un progetto le adotta.

Gli alberi di lavoro sono una scelta fra le altre, e hanno una conseguenza che la norma `.claude/skills/alberi-di-lavoro/RIFERIMENTO.md` governa: la memoria versionata vale per la branch su cui è scritta, e un albero aperto su una branch indietro riceve uno snapshot e un registro delle decisioni ben formati e vecchi. La memoria si legge allora dall'albero della branch più avanti, per percorso assoluto, senza copiarla né fonderla, e `tools/verifica-ripresa.py` segnala all'apertura ogni altro albero la cui branch abbia fatto avanzare `.claude/memory/`, nominandone il percorso. Con una branch di staging condivisa lo stesso fenomeno si presenta in forma più lieve, e lo snapshot `memory/index.md` porta per questo la riga degli ambienti con i commit di produzione e di staging sul remoto. Il principio sta nella sezione 22 di `PROJECT-SYSTEM.md`.

## Una suite deve raggiungere il servizio di prova

Le prove di integrazione possono essere verdi senza aver incontrato il database o l'emulatore: alcuni test runner saltano i casi che richiedono un servizio quando manca la variabile d'ambiente. La skill `prove-che-misurano` include `verifica-ambiente-test.py`, che un progetto istanzia nella propria cartella `tools/`: un controllo preliminare riusabile che richiede un URL locale esplicito e, su richiesta, una porta raggiungibile. Si esegue prima della suite nel commit locale e nella CI del progetto che lo adotta. Il controllo non dimostra che i test abbiano eseguito i casi attesi: il report va letto, e i limiti della piattaforma remota si misurano nello staging reale.

La skill opzionale [`pipeline-app`](.claude/skills/pipeline-app/SKILL.md) riconosce, nelle applicazioni per cui serve, quattro decisioni indipendenti: controlli prima del commit, CI dopo push o pull request, prova del runtime di destinazione e CD. Il gate la offre solo quando manifest, test, servizi o destinazione del progetto mostrano un bisogno concreto; l'hook pre-commit non si installa per default. La skill può sviluppare una fase o tutte quelle scelte e valuta OpenNext soltanto per un'app Next.js con funzioni server destinata a Cloudflare Workers. Due casi osservati ne spiegano l'origine, senza diventare configurazioni da copiare.

## Ogni capacità si raggiunge da un gate, e arriva spiegata

Una capacità del template esiste, per chi avvia o allinea un progetto, soltanto se l'inizializzazione o l'allineamento gliela propongono, e gliela propongono in modo utile soltanto se spiegano quando conviene e che cosa comporta rispetto alle alternative. La sezione 23 di `PROJECT-SYSTEM.md` ne fa un principio con una forma in tre parti, norma, procedura e conoscenza con le fonti, che la separazione fra test e produzione mostra per intero. Il presidio è doppio: `check-catalogo.py` verifica che ogni pacchetto abbia una voce nel catalogo attraversato dal gate dei pacchetti, e `check-raggiungibilita.py` verifica che ogni regola e ogni skill sia nominata da almeno un punto d'ingresso, salvo le capacità sempre attive, dichiarate in un elenco con il motivo di ciascuna. Alla prima corsa ha trovato una lacuna reale, la skill `studio-didattico` che nessun gate proponeva, ora portata dal pacchetto `documentazione-didattica`. Nessuno dei due controlli giudica la qualità della spiegazione, e lo dichiarano.

## Linea temporale del progetto (timeline-progetto)

Un progetto lungo accumula centinaia di microstep, e di ciascuno restano due cose che vivono separate: il fatto, nel work-log e nei commit, e la ragione per cui quel fatto è stato fatto così e non altrimenti, nel registro delle decisioni oppure da nessuna parte. Le due non si leggono insieme, quindi in pratica non si leggono, e la storia tecnica del progetto esiste su disco ed è illeggibile.

Il pacchetto opzionale `timeline-progetto` le mette in una linea sola, generata e non scritta: una linea temporale tenuta a mano diverge dal work-log entro la settimana e diventa una seconda fonte di verità di cui nessuno sa quale sia quella buona. L'aggancio fra un passo e la sua ragione si dichiara e non si indovina, in due forme che coprono due casi: una voce che cita una decisione ne eredita la motivazione, quando la scelta è architetturale e vive di vita propria; una voce che porta un campo `Ratio:` dichiara la ragione sul posto, quando la scelta tecnologica non merita una decisione architetturale ma non è nemmeno ovvia. Un passo senza né l'una né l'altra resta dichiarato scoperto, e non riceve una spiegazione inventata a posteriori: un perché dedotto da chi non c'era ha l'aspetto di una spiegazione e il valore di un'ipotesi, e una volta scritto nessuno lo distinguerà più da quelli veri.

L'artefatto e tutto ciò da cui deriva vivono nel repository e in nessun altro posto: niente entra nella directory di configurazione dell'account Claude né nella memoria automatica nativa, per lo stesso principio della sezione 15 dello standard. L'uscita è deterministica, senza data di generazione, perché il valore della linea temporale non è solo leggerla ma vederne il diff: una revisione che aggiunge tre microstep mostra tre righe nuove, e una che ne toglie uno lo dichiara invece di nasconderlo.

## Ragioni delle scelte tecniche (documentazione-didattica)

Il pacchetto opzionale `documentazione-didattica` aggiunge al registro dei fatti un racconto di come sono cambiate le scelte tecniche e schede numerate che entrano nel codice reale. Ogni scheda dichiara i percorsi che copre, così una modifica successiva rende visibile quando va riletta; le schede superate restano marcate e consultabili, senza riscrivere il ragionamento del passato. Gli strumenti controllano l'allineamento fra registro, racconto, indice e schede. Si propone ai progetti in cui qualcuno ha dichiarato di voler imparare dalle decisioni, non come obbligo documentale di ogni commit. Il dettaglio è nel [README del pacchetto](.claude/templates/documentazione-didattica/README.md).

## Controllo della memoria di progetto (memoria-di-progetto)

Il pacchetto opzionale `memoria-di-progetto` aggiunge `lint-memoria.py` ai progetti che tengono un registro cronologico. Il controllo segnala commit successivi all'ultima voce, voci chiuse senza data e voci che non dichiarano i file toccati. Distingue il silenzio dalla presenza di una traccia, senza giudicare la qualità di ciò che è stato scritto. Per essere eseguito con regolarità va richiamato nella direttiva che governa il registro, prima dei comandi di version control. Il dettaglio è nel [README del pacchetto](.claude/templates/memoria-di-progetto/README.md).

## Lista del lavoro aperto (roadmap)

Il pacchetto opzionale `roadmap` genera una lista del lavoro ancora aperto da un file dati versionato, ordinata per costo. Ogni esecuzione misura di nuovo il commit di riferimento, la distanza delle schede da HEAD, i controlli dichiarati dal progetto e la raggiungibilità dei link. Una voce può avere una sonda che rileva se una traccia testuale la smentisce: in quel caso resta visibile in una sezione separata, finché una persona non decide di rimuoverla. L'uscita è un derivato ignorato da git, disponibile anche in forma pronta da stampare. Il dettaglio è nel [README del pacchetto](.claude/templates/roadmap/README.md).

## Il gate dei pacchetti per settore

Con decine di voci in catalogo, il modo in cui si scelgono conta quanto le voci stesse. Un gate che le proponga una per una in fila è un gate che nessuno legge fino in fondo; uno che ne scelga tre a occhio nasconde le altre senza dirlo. La skill `gate-pacchetti` risolve il problema cambiando l'unità della domanda: il catalogo è diviso in dodici settori, e prima di aprire una tabella la skill riconosce dai fatti del progetto a quali settori esso appartenga. Un progetto ne ha due o tre su dodici, quindi la scelta passa da decine di domande a una decina, tutte pertinenti.

Il riconoscimento si dichiara e si fa correggere, perché è una ipotesi sul progetto e chi lo conosce è l'utente: si mostrano i settori riconosciuti con il fatto da cui li si è riconosciuti, e quelli esclusi con la ragione dell'esclusione. Dentro un settore riconosciuto ogni pacchetto arriva in tre frasi e mai meno, cioè che cosa fa in linguaggio di chi lo userà, perché a questo progetto potrebbe servire legando la ragione a un fatto di questo repository invece che al trigger generico, e che cosa costa, dove il costo comprende le dipendenze esterne, i token che un server MCP occupa a ogni turno anche quando non viene usato, e soprattutto le capacità che il pacchetto duplicherebbe.

La parte che rende il gate utile alla terza tornata invece che rumore è la riesecuzione. Non è un passo dell'inizializzazione soltanto: si rifà a ogni tornata di allineamento, perché entrambe le cose che lo governano cambiano nel tempo, il catalogo cresce e il progetto diventa qualcosa che all'inizio non era. Un progetto che a gennaio non raccoglieva fonti e a marzo ne raccoglie ha cambiato settore senza che nessuno lo abbia dichiarato. Alla riesecuzione si dichiara che cosa è cambiato dalla volta precedente, le voci già decise non si ripropongono come domande nuove ma si mostrano con la decisione presa, e si chiede solo per quelle il cui presupposto è cambiato. Per la stessa ragione un no si registra quanto un sì: una esclusione senza motivo è indistinguibile da una dimenticanza, e senza quella riga la tornata successiva ripropone la stessa voce alla stessa persona.

## Token economy

Il primo consumo di contesto non lo decide chi lavora: lo decide che cosa il progetto mette sotto `.claude/rules/`. Claude Code carica a ogni avvio, prima del primo messaggio, i `CLAUDE.md` e ogni regola priva di frontmatter `paths:`, e oltre una soglia complessiva, oggi 150.000 caratteri, la sessione si apre con un avviso; ben prima di quella soglia il carico si paga comunque, in contesto speso anche quando la norma non serviva e in aderenza, che cala quando molte norme lunghe competono per l'attenzione. Il template divide quindi le norme in due livelli con un criterio verificabile: resta in `.claude/rules/` la norma la cui applicabilità non dipende da una scelta di configurazione del progetto, mentre le altre vivono come `RIFERIMENTO.md` dentro la skill che le governa e si caricano quando la loro situazione si presenta, con una riga di innesco nell'indice del `CLAUDE.md` che nomina quella situazione con le parole con cui si presenta. Lo strumento `templates/tools/misura-istruzioni.py` misura il carico reale, lo elenca dal più pesante e fallisce oltre la soglia di guardia come passo di `pre-commit`, e il catalogo dei pacchetti dichiara quanti caratteri ciascuno aggiunge: la sezione 24 di `PROJECT-SYSTEM.md` racconta il caso, del 2026-09-28, in cui questo template superò il limite perché undici regole dichiaravano in prosa di caricarsi su richiesta mentre il meccanismo le caricava tutte.

La divisione si ripete dentro la regola che vale sempre, perché il criterio dice quale file resta attivo e non quanto possa pesare: la prescrizione si paga a ogni sessione, il caso osservato che la giustifica no. Il file sotto `.claude/rules/` tiene il principio, il formato, il divieto e il presidio; le misure, le date e le conseguenze che l'hanno prodotto vivono in `.claude/norme/<stesso nome>.md`, che sta fuori da `.claude/rules/` e non si carica all'avvio, e che l'allineamento propaga come propaga le regole. La misura di questo template il 2026-10-13: sette regole sempre attive valevano 88.445 caratteri e il carico complessivo 95.226 su una guardia di 100.000, cioè un progetto nasceva con il 95 per cento del budget già speso in materiale che non aveva scritto; divise le cinque più grosse, il carico è sceso a 63.894. Il tetto per file di `misura-istruzioni.py`, 15.000 caratteri, impedisce la ricrescita e ha il proprio `--autotest`.

Il sistema è progettato per non sprecare contesto: densità sopra completezza, caricamento on-demand di skill, schede e capitoli, niente riletture integrali (il motore di riconciliazione legge solo le schede pertinenti, i `.docx` si estraggono a fette), e il `CLAUDE.md` indicizza i satelliti invece di incorporarli. La regola `.claude/rules/token-economy.md` documenta anche le pratiche di igiene di sessione: il comando `/compact` va invocato proattivamente quando il contesto raggiunge il 40-60% (non aspettando il limite automatico) e può essere guidato con istruzioni esplicite; prima di `/clear` o di chiudere una sessione non ancora conclusa si fa scrivere a Claude un file `HANDOFF.md` con decisioni, pattern e file toccati; la finestra da un milione di token è utile come assicurazione ma non come obiettivo, dato che oltre i 120-150K token utili la qualità tende a degradare per accumulo di rumore; il principio "un task, una chat" mantiene il contesto fresco.

Quando serve di più, al gate dei pacchetti si propone uno stack di sette strumenti open source, uno per fronte di consumo: `ccusage` per la misurazione baseline (sempre, prima degli altri), `rtk` per l'output shell, `ponytail` per il codice generato, `context-mode` per l'output di tool pesanti, `caveman` per la prosa di risposta, `headroom` come compressore generale, e `claude-code-router` per il routing tra modelli. Nessuno è abilitato di default; ogni scelta richiede gate e conferma esplicita dell'utente per quel progetto.

Sul fronte specifico di un corpus di fonti da cui ragionare, il pacchetto `notebooklm-bridge` descritto sopra è anch'esso una leva di token economy: tiene il corpus fuori dal contesto dentro NotebookLM e vi fa ragionare Claude solo attraverso una sintesi citata, evitando di caricare in conversazione documenti che varrebbero centinaia di migliaia di token.

## Niente AI slop

Il template riconosce e fa evitare quattordici segni ricorrenti dei contenuti generati da un modello, sei nella prosa e otto nelle interfacce, partiti da un carosello portato dall'utente e riscontrati uno per uno su fonti primarie. Per la prosa la regola sta in `.claude/rules/interaction-style.md`, sezione "I segni del testo generato", e vale sempre: niente autorità senza nome, niente parallelismo negativo del tipo "non è X: è Y", niente raggruppamenti per tre per abitudine, niente frasi e paragrafi della stessa misura, niente gergo da chat, niente lessico di maniera, oltre al divieto dei trattini lunghi che la regola aveva già. Per le interfacce la regola `design-non-generico.md` entra nei progetti con un frontend e chiede una ragione scritta per ogni default: la palette crema con accento ambra o terracotta, la parola del titolo in corsivo, l'etichetta maiuscola sopra ogni titolo, la sezione in tre passi, le card dentro le card, le icone di repertorio, le decorazioni estranee al prodotto, lo stesso layout in ogni sezione; il contrasto WCAG del testo è l'unico vincolo senza eccezioni.

Il pacchetto `.claude/templates/anti-slop/` porta la guida, che per ogni segno dice perché si produce, come si riconosce e che cosa si fa invece, il registro `FONTI.md` con la fonte visiva di partenza e dodici fonti pubblicate, fra cui il catalogo "Signs of AI writing" della comunità di Wikipedia, la skill `frontend-design` di Anthropic, la guida di Anthropic al prompting estetico, uno studio sull'eccesso di vocabolario in quindici milioni di abstract, uno sui falsi positivi dei rilevatori verso chi non è madrelingua, e le linee guida di usabilità su icone e card. Porta anche due rilevatori deterministici a zero dipendenze, `lint-prosa.py` e `lint-ui.py`, che segnalano e non riscrivono: le fonti stesse avvertono che nessun rilevatore dimostra che un testo sia generato. La loro prima corsa sul template ha trovato il parallelismo negativo quattordici volte in sei file di sistema, la prevalenza delle triadi in sette, e nelle pagine HTML la palette calda e un catalogo di sezioni identiche, che lì è una scelta corretta; una revisione ha poi tolto i parallelismi da tutto il template, ridotto le triadi retoriche e ridisegnato la pagina con la palette calda. Nei commit manuali il passo `.githooks/pre-commit.d/anti-slop`, eseguito dall'hook di `readme-sync`, stampa le segnalazioni sui file in stage senza fermare il commit. Le due skill esterne restano complementari: `humanizer` riscrive un testo applicando il catalogo di Wikipedia e si clona in `.claude/skills/humanizer/`, `taste-skill` guida la generazione di un'interfaccia e si aggiunge con `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`; il pacchetto verifica il risultato di entrambe.

## Stato delle vulnerabilità dei progetti

La passata di allineamento mostra anche lo stato delle verifiche di sicurezza dei progetti, separato dalla conformità al template. `stato-vulnerabilita.py` qualifica i rapporti privati rispetto a data, riferimento Git, manifest e prove: un controllo mancante o scaduto resta visibile, e i rilievi noti non spariscono perché il rapporto è vecchio. La passata non esegue scansioni remote o aggiornamenti delle dipendenze.

La [procedura di ripresa](.claude/skills/riprendi/SKILL.md#vulnerabilita-runtime) guida la ricognizione quando serve, distinguendo codice, runtime, immagini, sistema operativo ed esposizione. Le correzioni si verificano per progetto prima del rilascio; il rapporto non certifica che un sistema sia privo di vulnerabilità. Il comando diretto è `python .claude/templates/tools/stato-vulnerabilita.py --radice .`; `--json` conserva il risultato strutturato e `--hook` mantiene il verdetto nel testo senza bloccare la sessione.

## Fonti a monte sorvegliate

Il template installa, configura, importa e consiglia materiale altrui: skill, server MCP, programmi, librerie, GitHub Action, modelli, e i repository che i filoni e lo scouting valutano. Ognuna di queste fonti cambia senza avvisare, e una scheda che la descrive ha lo stesso aspetto quando è vera e quando non lo è più. Lo strumento `.claude/templates/tools/fonti-a-monte.py` le censisce da sé in tutti i file del template, `docs/` compreso, le tiene in un registro unico, `.claude/templates/fonti-a-monte.json`, e all'apertura di ogni sessione le interroga a monte, dicendo quali hanno una versione nuova, sono state archiviate, rinominate o trasferite, hanno cambiato licenza o, per il feed di una fonte di scouting, hanno pubblicato segnalazioni nuove.

Non esiste un elenco di esclusi: ogni fonte si sorveglia, e porta scritto il suo ruolo, cioè che cosa il template ne fa, il motivo per cui ci sta, il pacchetto o il filone che la usa, la scheda che la descrive e la data dell'ultima verifica. Il documento generato `.claude/templates/fonti-a-monte.md` le elenca tutte per ruolo, e `chiudi` ferma il commit del template quando una fonte è senza ruolo, senza motivo o mai verificata, quando il documento non corrisponde al registro, o quando una scheda dichiara per un repository una licenza diversa da quella letta a monte. La prima revisione completa, il 2026-10-21, ha portato il registro a 176 fonti e ha corretto le schede di nove licenze sbagliate, sette repository rinominati o trasferiti e un server MCP raccomandato benché archiviato; il dettaglio sta nel README degli strumenti, `.claude/templates/tools/README.md`.

## Componenti del bundle

La mappa mostra i punti di ingresso principali. L'elenco completo dei pacchetti a cartella è generato per settore nella sezione successiva; per le altre voci vale il catalogo `PACKAGES.md`.

```
template-claude-developing/
  README.md                      questo file, solo per la repo, non trasportato nei progetti
  docs/
    feature-map.html             inventario completo delle feature con source e repo, apribile localmente
    project-flow.html            flusso di progetto annotato con tutte le feature e la tabella fonti
    guida-sessione.html          fonte unica del flusso di sessione: apertura, norme sempre attive e su richiesta, milestone con chiudi, chiusura, casi d'uso
  CLAUDE.md                      segnaposto di radice del template
  AGENTS.md                      istruzioni native di Codex per lavorare sul template
  CLAUDE.local.md                override personali, ignorato
  .agents/skills/                wrapper generati verso le skill canoniche
  .githooks/pre-commit           controllo del README e avvio dei passi opzionali sui commit manuali
  .githooks/commit-msg           rifiuto delle attribuzioni a un agente e degli oggetti oltre 72 caratteri
  .githooks/pre-commit.d/        controlli aggiuntivi; anti-slop segnala problemi senza bloccare
  .gitignore
  .claude/
    PROJECT-SYSTEM.md            fonte di verita della procedura, in sezioni numerate
    PROMPT-nuovo-progetto.md     prompt fisso per un progetto nuovo
    PROMPT-allinea-progetto-esistente.md   prompt fisso per un progetto esistente
    settings.json                permessi condivisi e variabili di progetto
    settings.local.json          permessi personali, ignorato
    rules/                       norme sempre attive: caricate a ogni avvio, contano nel budget
      browser-senza-finestra.md  stampa e cattura automatiche con chrome-headless-shell, mai il browser di sistema
      chat-non-e-memoria.md      tutto cio che si scrive in sessione si scrive anche su disco
      documenti-personali.md     documenti personali mai letti, convertiti o sintetizzati senza richiesta espressa
      git-commands-format.md     comandi git manuali, una riga per comando, contesto dichiarato
      interaction-style.md       stile della documentazione tecnica
      manual-screenshots.md      quando e come chiedere uno screenshot per i passi manuali
      security-permissions.md    modalita di permesso, sandbox, baseline deny e ask rules
      token-economy.md           pratiche di risparmio contesto, igiene sessione, stack 7 tool
    skills/
      init-project-system/       installa l'anatomia, modalita nuovo o allineamento
      sync-context/              misura la divergenza schede contro codice
      git-sync/                  prepara le operazioni git, non committa
      repo-status/               riepilogo dello stato del repository
      onboard/                   spiegazione completa del progetto per chi parte da zero
      sync-readme/               revisione della prosa pubblica e aggiornamento meccanico del README
      separazione-ambienti/      gate della separazione fra test e produzione, spiegato dalla guida del pacchetto
      prove-che-misurano/        norma su richiesta: le prove che passano senza misurare niente
      fonti-non-recuperabili/    norma su richiesta: le fonti web che non si riesce a leggere
      alberi-di-lavoro/          norma su richiesta: memoria versionata con piu alberi di lavoro
      identita-git/              norma su richiesta: identita git locale, alias SSH, account e gh
    agents/  commands/  hooks/  plugins/    livelli di orchestrazione, vuoti di default
    templates/
      PACKAGES.md  registro dei pacchetti opzionali offerti al init/align
      AGENTS.md  CLAUDE.md  CLAUDE.local.md  settings.json  gitignore.snippet  env.example  mcp.json  mcp.windows.json
      README.md  README-project.md
      agents/    code-reviewer.md  security-auditor.md  debugger.md  explorer.md  (agenti template, da copiare in .claude/agents/)
      memory/    index.md  progress.md  decisions.md
      context/   STACK.md  design-and-security.md  deployment.md  dev-testing.md  current-work.md  roadmap.md
      _notes/    DIARIO.md  RESOCONTO.md  TEST-CHECKLIST.md  RESUME-PROMPT.md
      latex/           pacchetto opzionale per progetti LaTeX, con script .ps1 e .sh
      knowledge-wiki/  pacchetto opzionale LLM Wiki (sources/ + wiki/ + schema + skill wiki-digest)
      book-to-skill/   pacchetto opzionale: skill book-digest (PDF in skill on-demand, locale)
      book-bib-extract/  pacchetto opzionale: skill book-bib-extract (anagrafica bibliografica da libri fisici/scansionati senza DOI), tools extract-titlepages.py e render-bib-registry.py, registro unificato con book-digest
      academic-researcher/  pacchetto opzionale: 9 skill di ricerca (5 da fonte, 1 nuova, 3 parzialmente stub), regola no-uncited-claims, documento di riferimento
      notebooklm-bridge/  pacchetto opzionale: loop di ricerca fondata NotebookLM gratuito + Claude, skill notebooklm-bridge, strumenti di verifica notebooklm-check.ps1/.sh
      learning-agent/   pacchetto opzionale: tutor di apprendimento guidato, 3 agent (tutor, kb-retriever, examiner), 3 skill/comandi (profile, learn, review), LEARNER_PROFILE.md, documento di riferimento
      codebase-learning/  pacchetto opzionale: comando /learn-repo a 5 fasi, subagent code-tutor, documento di riferimento
      claude-code-handoff/  pacchetto opzionale: handoff delle opzioni Claude Code auto-aggiornante (documento distillato, script update-handoff .ps1/.sh con rilevamento stallo fonte, comando /refresh-handoff, workflow GitHub Actions opzionale)
      stack-profiles/   pacchetto opzionale: profili di regole per stack (ts-mcp, python, react, n8n, generico), un profilo per progetto in rules/stack-profile.md
      hooks-starter/    pacchetto opzionale: 7 hook .ps1/.sh mai attivi di default + frammenti settings di attivazione
      agenti-terminale/  pacchetto opzionale: gestione di radici Claude Code e Codex isolate, ripristino, wipe e consumo
      lavoro-a-lotti/  pacchetto opzionale: registro riprendibile e presidio degli artefatti per lavori estesi
      memoria-di-progetto/  pacchetto opzionale: controllo delle tracce nel registro cronologico
      roadmap/         pacchetto opzionale: lista del lavoro aperto generata dallo stato corrente
      readme-sync/     pacchetto opzionale: indice navigabile, inventario dei pacchetti e controllo dei link del README
      rea/             pacchetto opzionale: capire un software di cui non si ha il sorgente, con il perimetro d'uso in RIFERIMENTO-uso.md
      separazione-ambienti/  guida ai paradigmi di separazione fra test e produzione, registro di 37 fonti e 9 casi, esempi annotati
      anti-slop/       pacchetto opzionale: 14 segni di prosa e interfacce generate, guida, 12 fonti, lint-prosa.py e lint-ui.py
      dev-skills/       pacchetto opzionale: 4 skill di sviluppo a scelta (test-generator, mcp-tool-scaffold, code-review, security-review)
      automation-starter/  pacchetto opzionale: headless-run .ps1/.sh (claude -p su abbonamento), workflow GitHub Actions opzionale via token setup-token, terza via nativa /schedule
      agent-catalog/    pacchetto opzionale: fetch mirato di subagent community da fonti flat (0xfurai), 3 comandi, script check-update dual-OS con stato tracciato
      tools/     render-diagrams.mjs  latest-screenshot.ps1  detect-ssh-profiles.py  check-account-hygiene  session-end-wipe  claude-incognito  README.md
```

## Indice dei README dei pacchetti

Ogni pacchetto a cartella porta con sé un proprio `README.md` di istanziazione sotto `.claude/templates/<nome>/`, che ne spiega il funzionamento su due piani, concettuale e operativo, con la mappa di istanziazione e i crediti agli strumenti open source. L'indice qui sotto viene rigenerato dal catalogo e dai README dei pacchetti con `readme-sync`; una cartella senza voce di catalogo o senza descrizione breve fa fallire il controllo. Le voci senza README dedicato, fra cui strumenti esterni e server MCP, vivono nel catalogo `PACKAGES.md`.

<!-- sync-readme:packages:start -->
**53 pacchetti a cartella** su **111 voci** del catalogo. Le altre voci non hanno un README di pacchetto dedicato.

### Fondamenta e igiene del progetto

- `guardia-pubblicazione` - Controlla prima del commit cartelle private, uscite di compilazione e artefatti da non pubblicare.: [.claude/templates/guardia-pubblicazione/README.md](.claude/templates/guardia-pubblicazione/README.md)
- `separazione-ambienti` - paradigmi di separazione fra test e produzione, spiegati e con le fonti: [.claude/templates/separazione-ambienti/README.md](.claude/templates/separazione-ambienti/README.md)
- `operations-log` - registro cronologico degli interventi operativi, con a che cosa servono e come sono stati verificati: [.claude/templates/operations-log/README.md](.claude/templates/operations-log/README.md)
- `gancio-globale` - un presidio pre-commit valido per ogni repository della macchina, compresi quelli che non esistono ancora, con core.hooksPath globale invece di un'installazione per progetto: [.claude/templates/gancio-globale/README.md](.claude/templates/gancio-globale/README.md)
- `readme-sync` - indice, pacchetti e link del README aggiornati da fonti verificabili: [.claude/templates/readme-sync/README.md](.claude/templates/readme-sync/README.md)
- `memoria-di-progetto` - controllo delle tracce nel registro cronologico: [.claude/templates/memoria-di-progetto/README.md](.claude/templates/memoria-di-progetto/README.md)
- `alignment` - controllo eseguibile delle affermazioni che invecchiano: scadenze, freschezza delle misure, domande aperte e invarianti: [.claude/templates/alignment/README.md](.claude/templates/alignment/README.md)
- `hooks-starter` - hook di automazione pronti, mai attivi di default: [.claude/templates/hooks-starter/README.md](.claude/templates/hooks-starter/README.md)
- `automation-starter` - headless e routine su abbonamento, senza API a consumo: [.claude/templates/automation-starter/README.md](.claude/templates/automation-starter/README.md)
- `stack-profiles` - profili di regole per gli stack ricorrenti: [.claude/templates/stack-profiles/README.md](.claude/templates/stack-profiles/README.md)
- `claude-code-handoff` - riferimento auto-aggiornante delle opzioni di Claude Code: [.claude/templates/claude-code-handoff/README.md](.claude/templates/claude-code-handoff/README.md)
- `anonymization` - guard-rail sui dati che identificano persone e infrastrutture reali: [.claude/templates/anonymization/README.md](.claude/templates/anonymization/README.md)
- `timeline-progetto` - linea temporale generata, un microstep per voce con la ragione tecnologica adottata: [.claude/templates/timeline-progetto/README.md](.claude/templates/timeline-progetto/README.md)
- `roadmap` - lista del lavoro aperto generata dallo stato corrente: [.claude/templates/roadmap/README.md](.claude/templates/roadmap/README.md)
- `micro-passi` - un passo per volta con l'output atteso, e il dettaglio nei documenti: [.claude/templates/micro-passi/README.md](.claude/templates/micro-passi/README.md)
- `comandi-ragionamento` - Sedici comandi a invocazione manuale per analisi critica, decisione, stile della risposta e produzione, senza costo di contesto e uguali in Claude Code e Codex.: [.claude/templates/comandi-ragionamento/README.md](.claude/templates/comandi-ragionamento/README.md)

### Macchine e continuità operativa

- `veeam-linux` - backup di una macchina Linux con Veeam Agent, dalla scelta della variante alla rilettura del punto di ripristino, con dieci trappole documentate: [.claude/templates/veeam-linux/README.md](.claude/templates/veeam-linux/README.md)
- `vps-baseline` - baseline di una macchina noleggiata da un fornitore cloud, verificata prima che applicata, con il presupposto dell'immagine del fornitore e le tre cose che si chiamano backup, più il seguito del ciclo di vita: la versione che si adotta, l'immagine fissata per impronta, la disdetta che tocca ogni nome: [.claude/templates/vps-baseline/README.md](.claude/templates/vps-baseline/README.md)

### Sicurezza informatica e assessment

- `grc-skills` - le skill di conformità di Sushegaad per ISO 27001, NIS2, GDPR e altre sei norme, in copia bloccata a una release che il template ricopia ogni mese e l'allineamento porta nei progetti: [.claude/templates/grc-skills/README.md](.claude/templates/grc-skills/README.md)
- `cyber-lab` - laboratorio isolato e offline di macchine virtuali e container per studiare la valutazione difensiva dei propri sistemi, che un progetto istanziato tira su con un comando: [.claude/templates/cyber-lab/README.md](.claude/templates/cyber-lab/README.md)

### Scrittura, documentazione e tipografia

- `documentazione-didattica` - il registro di perché una scelta è migliore di un'altra, accanto a quello di che cosa è accaduto: [.claude/templates/documentazione-didattica/README.md](.claude/templates/documentazione-didattica/README.md)
- `md-unwrap` - formatter Markdown a diff minimo per i paragrafi su riga continua: [.claude/templates/md-unwrap/README.md](.claude/templates/md-unwrap/README.md)
- `fix-typography` - accenti, accenti mancanti e trattini secondo le convenzioni tipografiche: [.claude/templates/fix-typography/README.md](.claude/templates/fix-typography/README.md)
- `anti-slop` - segni di prosa e interfacce generate, con fonti e due rilevatori: [.claude/templates/anti-slop/README.md](.claude/templates/anti-slop/README.md)
- `latex` - ambiente di build LaTeX: [.claude/templates/latex/README.md](.claude/templates/latex/README.md)
- `docx-to-docs` - `.docx` in albero `docs/` versionato: [.claude/templates/docx-to-docs/README.md](.claude/templates/docx-to-docs/README.md)
- `knowledge-wiki` - LLM Wiki accumulatoria: [.claude/templates/knowledge-wiki/README.md](.claude/templates/knowledge-wiki/README.md)
- `vault-di-progetto` - Un vault Obsidian sopra la memoria e la documentazione del progetto, fatto di soli collegamenti, con i plugin di base fissati per versione e impronta in un elenco che la passata porta ai progetti e che aggiorna anche i vault esistenti.: [.claude/templates/vault-di-progetto/README.md](.claude/templates/vault-di-progetto/README.md)

### Fonti, ricerca e corpus documentali

- `community-sources` - lettore di canali di community con un bot account ufficiale: [.claude/templates/community-sources/README.md](.claude/templates/community-sources/README.md)
- `verifica-link` - ogni collegamento scritto nei documenti del progetto confrontato con il registro delle fonti, con il perimetro dichiarato: [.claude/templates/verifica-link/README.md](.claude/templates/verifica-link/README.md)
- `doc-ingest` - ingestione incrementale di un corpus a zero token: [.claude/templates/doc-ingest/README.md](.claude/templates/doc-ingest/README.md)
- `book-to-skill` - PDF tecnico in skill on-demand: [.claude/templates/book-to-skill/README.md](.claude/templates/book-to-skill/README.md)
- `book-bib-extract` - anagrafica bibliografica da libri fisici/scansionati senza DOI: [.claude/templates/book-bib-extract/README.md](.claude/templates/book-bib-extract/README.md)
- `notebooklm-bridge` - ricerca fondata NotebookLM gratuito + Claude: [.claude/templates/notebooklm-bridge/README.md](.claude/templates/notebooklm-bridge/README.md)
- `academic-researcher` - ambiente di ricerca accademica e tecnica con brief e benchmark: [.claude/templates/academic-researcher/README.md](.claude/templates/academic-researcher/README.md)

### Voce, audio e trascrizione

- `voicestudio` - riconoscimento e sintesi vocale in locale, e la trascrizione di una fonte parlata con la sua provenienza: [.claude/templates/voicestudio/README.md](.claude/templates/voicestudio/README.md)

### Artefatti visivi e documentali

- `craft-apps` - dodici applicazioni desktop open source di grafica, video, PDF e documenti pilotate dall'agente via CLI o MCP, confinate alle cartelle del progetto, con scaricamento e aggiornamento verificati dall'impronta: [.claude/templates/craft-apps/README.md](.claude/templates/craft-apps/README.md)

### Domini scientifici e analisi dei dati

- `scientific-skills` - la mappa delle 166 skill scientifiche di K-Dense, con autore, licenza, codice eseguibile e sovrapposizioni: [.claude/templates/scientific-skills/README.md](.claude/templates/scientific-skills/README.md)

### Comprensione di una codebase

- `documento-stampa` - Dal Markdown al documento A4 in PDF con il design system del progetto, moduli da firmare compresi; astratto, senza valori di marca: [.claude/templates/documento-stampa/README.md](.claude/templates/documento-stampa/README.md)
- `analisi-codice` - analisi d'impatto del codice su più repository, con mappa generata delle occorrenze, link permanenti a riga, commit introduttivi da git blame e pagine con il design system del progetto: [.claude/templates/analisi-codice/README.md](.claude/templates/analisi-codice/README.md)
- `codebase-learning` - comprensione guidata di un progetto finito: [.claude/templates/codebase-learning/README.md](.claude/templates/codebase-learning/README.md)
- `rea` - capire come funziona un software di cui non si ha il sorgente, con le prove accanto a ogni conclusione: [.claude/templates/rea/README.md](.claude/templates/rea/README.md)

### Sviluppo, qualità e revisione del codice

- `dev-skills` - skill di sviluppo (test, scaffolding MCP, review): [.claude/templates/dev-skills/README.md](.claude/templates/dev-skills/README.md)
- `matt-pocock-skills` - la mappa fra le 37 skill di ingegneria di mattpocock e ciò che questo sistema già ha: [.claude/templates/matt-pocock-skills/README.md](.claude/templates/matt-pocock-skills/README.md)
- `superpowers` - mappa fra le skill di superpowers e il sistema, con i punti in cui prevale la regola del progetto e il peso all'avvio: [.claude/templates/superpowers/README.md](.claude/templates/superpowers/README.md)

### Apprendimento guidato

- `learning-agent` - tutor di apprendimento guidato di un topic: [.claude/templates/learning-agent/README.md](.claude/templates/learning-agent/README.md)

### Economia del contesto e misura del consumo

- `instradamento-modelli` - il lavoro meccanico dei subagent su un modello più economico, impostabile per account, con la misura dei token per modello: [.claude/templates/instradamento-modelli/README.md](.claude/templates/instradamento-modelli/README.md)

### Modelli locali e inferenza

- `llm-local` - offload del lavoro meccanico a un modello locale su CPU con colibri, con rilevamento dell'ambiente, runner a lotti riprendibile e banchi di velocità e correttezza: [.claude/templates/llm-local/README.md](.claude/templates/llm-local/README.md)

### Orchestrazione, sessioni e cataloghi di agenti

- `agenti-terminale` - radici isolate, ricostruzione, pulizia e consumo di Claude Code e Codex, quarantena e recupero delle sessioni dopo un crash dei terminali: [.claude/templates/agenti-terminale/README.md](.claude/templates/agenti-terminale/README.md)
- `lavoro-a-lotti` - registro riprendibile per lavori estesi su molti elementi: [.claude/templates/lavoro-a-lotti/README.md](.claude/templates/lavoro-a-lotti/README.md)
- `agent-catalog` - fetch mirato di subagent community da fonti flat: [.claude/templates/agent-catalog/README.md](.claude/templates/agent-catalog/README.md)
- `nimbalyst` - agenti in parallelo su worktree git separati in un'applicazione desktop nativa anche su Windows; se è già installata il gate chiede se usarla e ne mostra l'uso: [.claude/templates/nimbalyst/README.md](.claude/templates/nimbalyst/README.md)

### Strategia e gestione d'impresa

- `stratega-impresa` - sette skill per ragionare da stratega d'impresa, dalla diagnosi alla roadmap: [.claude/templates/stratega-impresa/README.md](.claude/templates/stratega-impresa/README.md)
<!-- sync-readme:packages:end -->

## Cosa non finisce nei progetti

Questo `README.md` di radice e la cartella `docs/` (con i due file HTML di documentazione) restano nella repository del template e non vengono copiati nei progetti. Gli strumenti di igiene dell'account, `check-account-hygiene` e `session-end-wipe`, agiscono sulla home dell'account Claude Code e non sul repository del progetto: il wipe si installa una volta per-account, non per-progetto. I file personali e locali, `CLAUDE.local.md` e `.claude/settings.local.json`, sono ignorati da git.

## Origine

Questo sistema non nasce da zero. E la distillazione di un modo di lavorare già maturato su un progetto reale e completo, ripulito dalle parti legate a quel dominio specifico e reso astratto e portabile. Le strategie riusabili emerse anche da altri progetti sono state innestate qui, scartando cio che era specifico di un singolo dominio o già coperto. Il risultato e un bundle unico, fatto del file di sistema, della skill di inizializzazione, della regola di identità git e delle skill di riconciliazione, che si copia in un progetto nuovo per rendere disponibili altrove queste stesse strategie.

## Come estendere il sistema

Il sistema cresce aggiungendo pacchetti al catalogo quando si trova uno strumento o un pattern utile, tipicamente open source. Il percorso è lo stesso ogni volta.

1. Trova lo strumento o il pattern e verifica cosa fa, come si installa e con quale licenza, cercando se esiste già invece di ricostruirlo.
2. Decidi il tipo. Un pacchetto a cartella scaffolda file nel progetto: vive sotto `.claude/templates/<nome>/` con un proprio `README.md` manifest, sul modello di `latex`, `knowledge-wiki`, `book-to-skill`. Uno strumento esterno non scaffolda nulla: è solo una voce di catalogo che si installa su conferma, sul modello di `code-context`, `caveman`, `graphify`.
3. Aggiungi una riga a `.claude/templates/PACKAGES.md` con un trigger concreto nella colonna "quando offrirlo", più cosa istanzia, note e crediti. Il trigger è cio che permette al gate di proporlo senza assumere.
4. Spiega lo strumento su due piani, concettuale e operativo: cosa risolve e perché, e i comandi per usarlo. La spiegazione va nel `README.md` del pacchetto, se a cartella, e in sintesi nel `README.md` di radice. Per un pacchetto a cartella aggiungi al suo README `<!-- readme-summary: descrizione breve -->`, poi esegui `sync-readme.py --write --bundle`: l'indice dei README viene rigenerato dal catalogo, senza una seconda lista da mantenere a mano.
5. Aggiungi il credito nella sezione "Riferimenti e strumenti open source", con il link al repo e la licenza.
6. Aggiorna le due mappe visive in `docs/`: `feature-map.html` (riga di catalogo nella sezione pertinente, badge Nuovo, contatore pacchetti opt-in) e `project-flow.html` (contatore pacchetti, riga nella tabella fonti se il pacchetto introduce una dipendenza open source non ancora elencata). Sono generate una volta e poi mantenute a mano: un pacchetto o una funzionalità aggiunta al sistema senza questo passo le lascia disallineate rispetto a `PACKAGES.md`, com'è già successo una volta. Questo passo si applica a ogni estensione del sistema, non solo ai pacchetti a se stanti: anche una funzionalità che cambia il numero o la natura di skill, regole o agenti va riflessa negli stessi contatori.
7. Non serve toccare il gate, ma serve scegliere il settore. La skill `gate-pacchetti` legge `PACKAGES.md`, riconosce a quali dei dodici settori il progetto appartenga e propone i pacchetti dei soli settori riconosciuti, mostrandone il recap d'uso all'attivazione: un pacchetto nuovo entra quindi in un settore e in uno solo, e quello giusto è il settore da cui un utente lo cercherebbe partendo dall'obiettivo del proprio progetto, non quello che ne descrive meglio la tecnica. Se nessun settore lo accoglie senza forzature, il pacchetto sta annunciando che ne serve uno nuovo, e un settore nuovo si apre con la propria frase di riconoscimento come gli altri.
8. Valida su un progetto reale, anche solo in simulazione di sola lettura, e registra l'esito in `CASE-STUDIES.md` come voce anonima: perché, come e dove funziona meglio.
9. Le operazioni git restano manuali: prepara i file e lascia commit e push all'utente.

Due principi guida nella scelta. Si preferisce non introdurre stato globale o dipendenze pesanti: meglio un pacchetto self-contained e versionato col progetto. E non si propone un pacchetto se il progetto fornisce già quella capacità nativamente, per non duplicare.

## Riferimenti e strumenti open source

Il sistema integra o adatta alcuni strumenti e pattern open source:

- `claude-code-guide` di Cranot, guida community auto-aggiornante alle funzionalità di Claude Code (nessuna licenza dichiarata nel repository; il pacchetto `claude-code-handoff` ne distilla i contenuti fattuali invece di copiarla, e la fonte grezza scaricata resta locale non versionata), fonte del pacchetto `claude-code-handoff` e origine dei pacchetti `stack-profiles`, `hooks-starter` e `dev-skills` attraverso il bundle di template generato dall'utente: https://github.com/Cranot/claude-code-guide
- `markdown-it-py`, porting Python del parser CommonMark `markdown-it`, dipendenza di sviluppo del pacchetto `md-unwrap` che ne abilita l'oracolo di rendering (licenza MIT): https://github.com/executablebooks/markdown-it-py
- `Prettier`, formatter multi-linguaggio la cui opzione `--prose-wrap never` risolve lo stesso problema di `md-unwrap` normalizzando però anche liste, tabelle, titoli ed escaping (licenza MIT); documentato come alternativa nel README del pacchetto, non adottato come default perché non è a diff minimo: https://github.com/prettier/prettier
- `create-pull-request` di peter-evans, action GitHub usata dal workflow opzionale del pacchetto `claude-code-handoff` per aprire la pull request di aggiornamento (MIT): https://github.com/peter-evans/create-pull-request
- `code-context-provider-mcp` di AB498, server MCP tree-sitter in WebAssembly (licenza MIT), per struttura e simboli del codice: https://github.com/AB498/code-context-provider-mcp
- `DiscordChatExporter` di Tyrrrz, esportatore di canali Discord orchestrato da `export-discord.py` del pacchetto `community-sources` per le esportazioni ampie e rare; resta esterno al repository e non vi entra (licenza MIT): https://github.com/Tyrrrz/DiscordChatExporter
- `Arctic Shift`, archivio pubblico di terze parti di Reddit e successore di Pushshift, con una API documentata e senza credenziali: è la via su cui poggia `fetch-reddit.py` del pacchetto `community-sources`, e ciò che se ne ricava si annota come tratto da un archivio e non dalla fonte viva, perché un archivio ha latenza verso il presente e memoria di ciò che l'originale ha cancellato: https://github.com/ArthurHeitmann/arctic_shift
- `certifi`, archivio di radici dei certificati tenuto aggiornato, dipendenza facoltativa di `fetch-reddit.py`: senza di esso una radice scaduta nell'archivio di sistema rende irraggiungibili al programma siti che rispondono a qualunque browser, e in una corsa reale è costato centotrenta fonti dichiarate irraggiungibili mentre erano in piedi (licenza MPL-2.0): https://github.com/certifi/python-certifi
- `VoiceStudio` di debpalash, riconoscimento e sintesi vocale interamente in locale in 646 lingue, con una API HTTP compatibile con l'interfaccia OpenAI e un server MCP: è il servizio su cui poggia il pacchetto `voicestudio`, resta esterno al repository e i modelli hanno licenze proprie distinte da quella dell'applicazione (licenza AGPL-3.0): https://github.com/debpalash/VoiceStudio
- `scientific-agent-skills` di K-Dense, libreria di 166 skill scientifiche per lo standard aperto Agent Skills con oltre cento basi di dati, descritta in arXiv:2609.00065; il pacchetto `scientific-skills` non la vendora e non la installa, ne genera la mappa per la scelta (licenza del repository MIT, con alcune skill sotto licenze diverse fra cui cinque proprietarie): https://github.com/K-Dense-AI/scientific-agent-skills
- `skills` di Matt Pocock, trentasette skill di ingegneria distribuite come plugin di Claude Code e come collezione installabile file per file; il pacchetto `matt-pocock-skills` ne è la mappa rispetto alle capacità già presenti in questo sistema (licenza MIT): https://github.com/mattpocock/skills
- `Claude-Skills-Governance-Risk-and-Compliance` di Sushegaad, trentasei skill di conformità (ISO 27001, NIS2, GDPR, NIST CSF e altre) aggiornate ogni mese con una release; il pacchetto `grc-skills` ne tiene nove in copia bloccata e le ricopia a ogni release (licenza MIT): https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance
- `book-to-skill` di virgiliojr94, per pre-digerire un PDF tecnico in skill: https://github.com/virgiliojr94/book-to-skill
- `python-docx`, libreria per leggere e scrivere documenti Word, base del pacchetto `docx-to-docs` (licenza MIT): https://github.com/python-openxml/python-docx
- `markitdown` di Microsoft, motore di default del pacchetto `doc-ingest` per l'estrazione multi-formato (`.pdf`, `.docx`, `.pptx`, `.xlsx`, `.html`) in Markdown (licenza MIT): https://github.com/microsoft/markitdown
- `Docling` di IBM Research, motore accurato opzionale di `doc-ingest` per PDF con layout complessi (codice open source; licenze dei pesi dei modelli di layout da verificare all'installazione): https://github.com/docling-project/docling
- `pytesseract`, wrapper del motore OCR `tesseract-ocr`, fallback opzionale di `doc-ingest` sui PDF senza testo nativo (entrambi Apache-2.0): https://github.com/madmaze/pytesseract
- `LiteDoc` di 0xovo, convertitore `.pdf` in Markdown interamente nel browser, senza dipendenze server (licenza MIT): alternativa manuale per conversioni singole quando non si vuole installare nulla, non scriptabile da un agente, non adottata direttamente in `doc-ingest`: https://github.com/0xovo/LiteDoc
- `PyMuPDF4LLM`, motore "veloce" citato dalla guida pdf-to-markdown di mcp.directory che ha ispirato l'architettura a due motori di `doc-ingest`; non adottato perché si appoggia a `PyMuPDF`, sotto doppia licenza AGPL-3.0 o commerciale, da valutare caso per caso nei progetti proprietari: https://github.com/pymupdf/pymupdf4llm
- NotebookLM di Google, motore di recupero ancorato alle fonti alla base del pacchetto `notebooklm-bridge`; usato nel piano gratuito accessibile da browser (https://notebooklm.google.com), che non espone un'API pubblica per consumatori. L'unica API ufficiale è quella Enterprise su Google Cloud, a pagamento e non usata dal pacchetto
- `PleasePrompto/notebooklm-mcp`, server MCP della community che pilota il NotebookLM gratuito nel browser via Patchright riusando un profilo Chrome con login persistito (licenza MIT), base del modo assistito di `notebooklm-bridge`, archiviato dall'autore e verificato tale il 2026-10-21, quando il template ha tolto quel modo; non ufficiale, automazione del browser in zona grigia dei ToS: https://github.com/PleasePrompto/notebooklm-mcp
- `jacob-bd/gemini-notebook-mcp-cli`, già `notebooklm-mcp-cli`, che dal 2026-10 si descrive come accesso a «Gemini Notebook» via CLI, MCP e skill (https://github.com/jacob-bd/gemini-notebook-mcp-cli), e `julianoczkowski/notebooklm-mcp-2026` (https://github.com/julianoczkowski/notebooklm-mcp-2026), alternative community mai adottate, citate come base di un eventuale fork
- Fonti della separazione fra test e produzione, registrate una per una con data, licenza, stato di lettura e citazioni in `.claude/templates/separazione-ambienti/FONTI.md`. Le principali: The Twelve-Factor App di Adam Wiggins (https://12factor.net/); Patterns for Managing Source Code Branches di Martin Fowler (https://martinfowler.com/articles/branching-patterns.html); A successful Git branching model di Vincent Driessen con la nota del 2020 (https://nvie.com/posts/a-successful-git-branching-model/); trunkbaseddevelopment.com di Paul Hammant (https://trunkbaseddevelopment.com/); Feature Toggles di Pete Hodgson (https://martinfowler.com/articles/feature-toggles.html); Continuous Delivery di Jez Humble (https://continuousdelivery.com/); le capacità DORA (https://dora.dev/capabilities/); Canarying Releases del Google SRE Workbook (https://sre.google/workbook/canarying-releases/); Evolutionary Database Design di Pramod Sadalage e Martin Fowler (https://martinfowler.com/articles/evodb.html); OWASP Secrets Management Cheat Sheet (https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html); la documentazione di Docker Compose, git-worktree, Firebase, Vercel, Odoo, Proxmox VE, Next.js e nginx
- LLM Wiki, pattern di Andrej Karpathy: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- mermaid-cli del progetto Mermaid, usato dalla resa dei diagrammi: https://github.com/mermaid-js/mermaid-cli
- `caveman` di JuliusBrussee, riduzione dei token di output a scelta dell'utente: https://github.com/juliusbrussee/caveman
- `token-optimizer-mcp` di ooples, misura del risparmio di token per agente, ottimizzazione del contesto e grafo di conoscenza locale condiviso fra client, via MCP (licenza MIT): https://github.com/ooples/token-optimizer-mcp
- `graphify` di Graphify-Labs, già di safishamsi, grafo di conoscenza di codice e documenti (licenza Apache-2.0): https://github.com/Graphify-Labs/graphify
- `rea` (Reverse Engineer Anything) di morluto, server MCP e riga di comando per capire un software di cui non si ha il sorgente (licenza MIT): https://github.com/morluto/rea - i motori di analisi che pilota non appartengono al progetto e hanno licenza propria, che REA non fornisce: Ghidra è libero, Hopper, IDA Pro con i decompilatori Hex-Rays e JEB sono commerciali
- `humanizer` di blader, skill che rimuove i segni di scrittura AI dal testo (licenza MIT): https://github.com/blader/humanizer
- `taste-skill` di Leonxlnx, skill di design-taste per interfacce non generiche (licenza MIT): https://github.com/Leonxlnx/taste-skill
- `ccusage` dell'organizzazione ccusage, già di ryoppippi, misura baseline del consumo token per sessione e modello (MIT): https://github.com/ccusage/ccusage
- `rtk` di rtk-ai, comprime l'output shell (git, cargo, pytest, npm, 100+ comandi) prima che entri nel contesto (Apache-2.0 il nucleo, BUSL-1.1 il motore di compressione e il proxy, gratuiti in produzione): https://github.com/rtk-ai/rtk
- `ponytail` di DietrichGebert, impone la disciplina "senior developer pigro" al codice generato (MIT): https://github.com/DietrichGebert/ponytail
- `context-mode` di mksglu, sandboxa l'output di tool pesanti (Playwright, log, dump) in SQLite locale (Elastic License 2.0, sorgente disponibile ma non open source): https://github.com/mksglu/context-mode
- `headroom` di headroomlabs-ai, già di chopratejas, proxy locale che comprime l'input dell'LLM (Apache-2.0): https://github.com/headroomlabs-ai/headroom
- `claude-code-router` di musistudio, routing automatico tra modelli per costo API (MIT): https://github.com/musistudio/claude-code-router
- `claude-mem` di thedotmack, memoria semantica persistente cross-sessione SQLite e Chroma, tutto locale (Apache-2.0): https://github.com/thedotmack/claude-mem
- `codebase-memory-mcp` di DeusData, grafo strutturale del codice con call chain, 162 linguaggi via tree-sitter (MIT): https://github.com/DeusData/codebase-memory-mcp
- `andrej-karpathy-skills` di multica-ai, già di forrestchang, quattro principi comportamentali anti-over-engineering come skill e plugin Claude Code (MIT): https://github.com/multica-ai/andrej-karpathy-skills
- `code-simplifier`, plugin ufficiale Anthropic per semplificazione del codice prodotto: https://github.com/anthropics/claude-plugins-official
- `github-mcp-server`, server MCP ufficiale GitHub per issue, PR, code search e repository management (MIT): https://github.com/github/github-mcp-server
- `context7` di Upstash, documentazione aggiornata di librerie e framework via MCP (MIT): https://github.com/upstash/context7
- `playwright-mcp`, server MCP ufficiale Microsoft per automazione browser e test E2E (Apache-2.0): https://github.com/microsoft/playwright-mcp
- `multiclaude` di dlorenc, supervisore per feature branch paralleli con gate di review umana (MIT): https://github.com/dlorenc/multiclaude
- `psmux`, tmux nativo per Windows senza WSL, con supporto agent teams Claude Code (MIT): https://github.com/psmux/psmux
- `nimbalyst`, spazio di lavoro desktop che fa lavorare più agenti in parallelo su worktree git separati, nativo anche su Windows (MIT): https://github.com/nimbalyst/nimbalyst
- `colibri` di JustVugg, motore di inferenza in C per modelli a esperti su CPU senza scheda grafica, con gli esperti letti dal disco, base del pacchetto `llm-local` (Apache-2.0): https://github.com/JustVugg/colibri
- `Greenbone Community Edition` (OpenVAS), scanner di vulnerabilità di rete, alternativa aperta a Nessus, fra gli strumenti del laboratorio `cyber-lab` (GPL-2.0 e AGPL-3.0): https://github.com/greenbone/openvas-scanner
- `Nuclei` di ProjectDiscovery, scanner a modelli per verifiche di sicurezza ripetibili, nel laboratorio `cyber-lab` (MIT): https://github.com/projectdiscovery/nuclei
- `tmux-claude-hatch` di craftzdog, già `tmux-claude-session-manager`, plugin tmux che apre una sessione Claude Code in un popup per cartella di progetto, con un selettore fzf che mostra che cosa sta facendo ciascuna (MIT): https://github.com/craftzdog/tmux-claude-hatch
- `claudecode.nvim` di coder, plugin Neovim con protocollo MCP WebSocket in Lua pura (MIT): https://github.com/coder/claudecode.nvim
- `sentry-mcp`, server MCP ufficiale Sentry per stack trace e correlazione errori-release: implementazione ufficiale Sentry
- `figma-mcp`, server MCP ufficiale Figma per accesso all'albero dei nodi del design: implementazione ufficiale Figma
- `vercel-mcp`, server MCP ufficiale Vercel per monitoraggio deploy e variabili d'ambiente: implementazione ufficiale Vercel
- `linear-mcp`, server MCP ufficiale Linear per CRUD issue e sprint (richiede piano Standard+): implementazione ufficiale Linear
- `zotero-mcp` di 54yyyu, MCP per la libreria bibliografica Zotero con ricerca semantica e CLI, base del pacchetto `academic-researcher`: https://github.com/54yyyu/zotero-mcp
- `Academix` di xingyulu23, MCP di ricerca letteratura aggregata su OpenAlex, DBLP, Semantic Scholar, arXiv e Crossref con export BibTeX: https://github.com/xingyulu23/Academix
- `Feynman` di Companion-Inc, CLI MIT di ricerca e audit paper/codice, opzione da collaudare prima dell'uso predefinito: https://github.com/Companion-Inc/feynman
- `OpenAlex MCP` di OurResearch, server ufficiale MIT per ricerca e risoluzione di riferimenti: https://github.com/ourresearch/openalex-mcp-server
- `semantic-scholar-mcp` di akapet00, MCP di ricerca su Semantic Scholar con export BibTeX e tracking di sessione: https://github.com/akapet00/semantic-scholar-mcp
- `mcp-refchecker` di JonasBaath, MCP di verifica anti-hallucination delle citazioni contro Semantic Scholar, OpenAlex e Crossref (costruito su `academic-refchecker`, MIT): https://github.com/JonasBaath/mcp-refchecker
- GROBID, motore open source di parsing PDF scientifico in XML/TEI strutturato, mantenuto da Luca Foppiano/Inria dal 2011, usato dal pacchetto `academic-researcher` per la lettura profonda dei paper
- `paper-qa` (PaperQA2) di Future-House, framework RAG Apache-2.0 per corpus scientifici con citazioni da controllare: https://github.com/Future-House/paper-qa
- `arxiv-cli` di AstraBert, CLI standalone per recupero rapido di paper arXiv senza MCP (licenza MIT): https://github.com/AstraBert/arxiv-cli
- `knowledge-mcp` di olafgeibig, knowledge base locale con RAG ibrido vettoriale più grafo basato su LightRAG, base del pacchetto `learning-agent`: https://github.com/olafgeibig/knowledge-mcp
- `anki-mcp-server` del progetto ankimcp, proxy locale verso AnkiConnect per spaced repetition senza telemetria, base del pacchetto `learning-agent`: https://github.com/ankimcp/anki-mcp-server (ankimcp.ai)
- `serena` di oraios, grafo semantico del codice via language server per navigazione a livello di simbolo su 20-40+ linguaggi (SolidLSP con licenza MIT, l'applicazione e il pacchetto `serena-agent` con GPL-3.0-or-later), base del pacchetto `codebase-learning`: https://github.com/oraios/serena
- `repomix` di yamadashy, snapshot consolidato dell'intera codebase ottimizzato per l'AI (MIT), base del pacchetto `codebase-learning`: repomix.com
- `deepwiki-skill` di natsu1211, generazione di documentazione con citazioni precise a riga (analyze/generate/validate), base del pacchetto `codebase-learning`: https://github.com/natsu1211/deepwiki-skill
- DeepWiki MCP, endpoint remoto ufficiale per Q&A architetturale su repository GitHub pubbliche già indicizzate, gratis solo per repo pubblici, usato dal pacchetto `codebase-learning`: mcp.deepwiki.com
- `claude-code-action` di Anthropic, documenta il meccanismo del token di abbonamento (`claude setup-token`) per l'autenticazione su GitHub Actions senza chiave API, base della seconda via del pacchetto `automation-starter`: https://github.com/anthropics/claude-code-action
- `0xfurai/claude-code-subagents`, 138 subagent per stack/framework distribuiti come file Markdown flat senza plugin, fonte fetchable del pacchetto `agent-catalog` (licenza MIT): https://github.com/0xfurai/claude-code-subagents
- `hesreallyhim/awesome-claude-code`, indice curato di riferimenti ad altri repository, tracciato dal pacchetto `agent-catalog` come fonte "meta" per la scoperta di nuove fonti (licenza non dichiarata dal repository): https://github.com/hesreallyhim/awesome-claude-code
- `wshobson/agents`, marketplace di plugin nativo Claude Code con 194 agent per dominio, riga di catalogo `wshobson-agents` (licenza MIT): https://github.com/wshobson/agents
- `VoltAgent/awesome-claude-code-subagents`, marketplace di plugin nativo Claude Code con 163 agent in 10 categorie, riga di catalogo `voltagent-subagents` (licenza MIT): https://github.com/VoltAgent/awesome-claude-code-subagents

## Versionamento del repository

L'identità git e il remoto si configurano localmente secondo la skill `identita-git`, usando i valori rilevati sulla macchina che ospita il clone. `git add`, commit e push restano operazioni manuali dell'utente.

## Studio firmware e piccoli server

Il [filone firmware e microserver](docs/filone-microcontrollori-e-microserver.md), indicizzato nei [filoni](docs/FILONI.md), raccoglie strumenti browser candidati, costi da verificare e distinzione MCU/Linux. Nessun nuovo pacchetto o server MCP è installato.

## Allineamento visibile e posta fra agenti

La [consegna del30/10](docs/allineamento-e-posta-sessioni.md) rende visibili ritardo e pacchetti nuovi del template all’apertura, conserva una ricevuta della passata nel progetto e mostra scadenze delle esclusioni. I launcher Claude e Codex degli account numerati espongono la stessa cassetta su file, limitata a un perimetro aggiuntivo esplicito; la lettura ai giri di lavoro non è una notifica push. Le procedure e la memoria rimangono canoniche nel progetto, con pulizia di fine processo per ciascun account Codex e hook per Claude. Nessun commit o comando ricevuto è automatico.
