# Filoni verticali del mandato di novembre 2026: lettura alla fonte e chiusura

> Documento dei filoni verticali aperti il 2026-11-12 dal mandato del proprietario, cioè l'onda 4 di `docs/piano-potenziamento-2026-11.md`. Per ogni fonte risponde alle quattro domande di `docs/FILONI.md`, che cosa fa, a quale progetto serve, che cosa costa, come si toglie, e dichiara la chiusura: voce di catalogo, osservazione, oppure archiviata con la ragione. Indice dei filoni in `docs/FILONI.md`.

## Come leggere questo documento

Le fonti sono state lette il 2026-11-16 da subagent attraverso l'API di GitHub: metadati, README, albero di primo livello e, dove indicato, un file specifico come la licenza o uno script di hook. Nessuna è stata installata e nessuna è stata provata su un progetto: ogni chiusura qui sotto è quindi un giudizio sulla fonte letta, non su una corsa. Dove una voce è entrata nel catalogo, la riga del catalogo dice «non provato qui», e il primo progetto che la usa è la sua prova. Le letture grezze, con ciò che di ogni fonte non è stato letto, stanno nel livello privato del template.

La regola che decide fra le tre chiusure è la stessa per tutte. Entra nel catalogo ciò che ha una licenza che lo consente, un modo di togliersi dichiarato, nessun dato che esce senza che lo si sappia, e un trigger che il gate sa riconoscere da un progetto. Resta un'osservazione ciò che è interessante ma ha una di queste quattro cose non nota o non accettabile oggi. Si archivia ciò che duplica una capacità che il template ha già, o che contrasta con una sua regola.

## Diagrammi e reti

La fonte indicata dal proprietario è `https://github.com/Agents365-ai/drawio-skill`, licenza MIT, 10.794 stelle e ultimo push del 2026-11-10. Genera file `.drawio` modificabili da una descrizione o da sorgenti reali, cioè Terraform, Kubernetes, docker-compose, SQL, OpenAPI, AsyncAPI, Protobuf, GraphQL e gli import di un codice, e dichiara una sincronizzazione che conserva il layout sistemato a mano, viste multiple da un modello, un confronto di deriva e l'esportazione in HTML interattivo. Ha una forma predefinita per le topologie di rete, con le forme Cisco di draw.io. Serve al progetto di disegno di rete e a ogni progetto che ha un'architettura da tenere allineata al codice. Costa l'applicazione desktop di draw.io, che è il prerequisito, e Graphviz se si vuole il layout automatico; non ha servizi accesi. L'unico traffico dichiarato sono le icone dei loghi caricate da un CDN al momento del rendering, che l'opzione `--embed` evita. Si toglie cancellando la cartella della skill. Funziona con Claude Code e con Codex.

Chiusura: voce di catalogo, `drawio-skill`, nel settore degli artefatti visivi. Un limite va detto prima che qualcuno lo scopra sul progetto di rete: la forma per le topologie parte da una descrizione in testo e non da un inventario. Per un progetto che ha già l'inventario degli apparati in un file di dati, il passo che manca è una trasformazione da quell'inventario alla descrizione, ed è lavoro deterministico da scrivere nel progetto, non una capacità della skill.

Sulla richiesta di completare la ricerca, i candidati si dividono in due gruppi che rispondono a domande diverse. Il primo è il diagramma scritto come testo, che vive nel repository e si confronta con `git diff`: `https://github.com/mermaid-js/mermaid`, MIT, che il template usa già come forma predefinita dei diagrammi, e `https://github.com/d2lang/d2`, MPL-2.0. Il server MCP ufficiale di draw.io, `https://github.com/jgraph/drawio-mcp`, Apache-2.0, fa da un'altra strada ciò che fa la skill, e per la regola sul costo dei server MCP la skill viene prima. Restano osservazioni: non aggiungono al template qualcosa che Mermaid e la skill non coprano.

Il secondo gruppo è la visualizzazione interattiva di una rete vera, ed è una cosa diversa da un diagramma: parte da un inventario o da una scansione e si aggiorna. `https://github.com/netbox-community/netbox-topology-views`, Apache-2.0, disegna la topologia dall'inventario di NetBox e dai cavi registrati, ed esporta verso draw.io: è la scelta giusta solo dove NetBox esiste già, perché da solo non si installa. `https://github.com/scanopy/scanopy`, AGPL-3.0, scansiona la rete a intervalli con un demone e produce mappe che si aggiornano da sé; chiede un servizio sempre acceso, un account da creare e fa scansione attiva, quindi è materia del progetto del laboratorio e solo sulle proprie reti, non del template. Entrambe restano osservazioni, con questa regola di scelta: se il progetto ha un inventario strutturato, la mappa si genera da quello e si esporta in HTML con la skill; se non lo ha e la rete è propria, si valuta uno strumento che scansiona.

## Modellazione 3D e CAD

La prima scelta resta il programma CAD della suite Craft, per la regola che vale in tutto il mandato: ciò che un programma della suite sa fare in locale si propone prima di una libreria o di un servizio. La skill `craft-apps` lo rileva e lo usa.

`https://github.com/EL4CTEO/blender-skills`, MIT, 1.283 stelle, porta ventotto skill per i flussi di Blender, dalla modellazione al rendering all'esportazione verso i motori di gioco, e dichiara sessantasette prove eseguite con Blender senza interfaccia. Serve ai due progetti audio del proprietario per la modellazione delle casse e a ogni progetto che produce un modello 3D. Costa Blender 5.2 o successivo installato; il server MCP per Blender è dichiarato facoltativo, e senza di esso l'agente lancia Blender in sottofondo. Si toglie con l'opzione di disinstallazione del suo installatore. Funziona con entrambi i client. Chiusura: voce di catalogo, `blender-skills`. La misura di efficacia che il README offre è una pagina di confronto visivo non letta: vale come affermazione dell'autore.

`https://github.com/earthtojake/text-to-cad`, MIT, 26.417 stelle, fa scrivere all'agente modelli CAD come script Python ed esporta nei formati di fabbricazione; copre anche schede elettroniche, analisi di sforzo e disegni tecnici. La capacità è reale e ampia, ma due cose la tengono fuori dal catalogo oggi. L'installazione consigliata è uno script scaricato dalla rete ed eseguito subito, che per dichiarazione installa in ogni applicazione agente trovata sulla macchina e registra un server MCP; e per impostazione predefinita invia statistiche d'uso e rapporti di errore. Né lo script né il modo di spegnere l'invio sono stati letti. Chiusura: osservazione. Diventa voce di catalogo quando qualcuno avrà letto l'installazione manuale e l'informativa, e solo nella forma manuale, per un solo client alla volta.

`https://github.com/wheresryan22/anatomy` è già una voce di catalogo dal 2026-11-16: disegna figure isometriche che spiegano un meccanismo, e non è uno strumento di modellazione.

## Documenti e fiscale

`https://github.com/Stirling-Tools/Stirling-PDF`, 96.750 stelle, è una piattaforma per i PDF che gira in un contenitore: unione, divisione, firma, conversione, OCR, con un'API e flussi senza codice. La licenza non è una sola: il corpo è MIT, alcune cartelle hanno una licenza propria non letta, e il progetto si dichiara a nucleo aperto con un'offerta a pagamento. Dichiara di non mandare i documenti a servizi esterni. Per il lavoro che il template conosce, cioè estrarre testo, fare OCR e produrre un PDF, la suite Craft lo fa già in locale senza un servizio acceso, ed è quella che `craft-apps` propone. Chiusura: osservazione. Stirling-PDF ha senso dove serve un servizio condiviso da più persone o una pipeline chiamata via API da un altro programma, e in quel caso è un servizio da ospitare, materia del progetto che lo ospita.

`https://github.com/paperless-ngx/paperless-ngx`, GPL-3.0, 48.164 stelle, è un archivio documentale da ospitare in proprio: acquisisce, fa OCR, indicizza. È uno strumento per i documenti personali, e la regola `documenti-personali.md` decide come il template lo tratta: si può installare e configurare, i documenti che contiene non si leggono, non si convertono e non si indicizzano da una sessione senza una richiesta espressa che li nomini. Chiede un servizio sempre acceso. Chiusura: osservazione, da proporre al progetto fiscale e a quello del laboratorio come servizio da ospitare, non come pacchetto del template.

## Scrittura

Alla domanda del proprietario, se `https://github.com/blader/humanizer` funzioni bene, la risposta onesta ha tre parti. La fonte, alla versione 4.0.0, dichiara due misure di segno opposto: in una prova alla cieca i giudici avrebbero preferito la sua riscrittura sedici volte su sedici, con un protocollo che non è stato letto, e nello stesso README scrive che i rilevatori segnalano ancora la maggior parte di ciò che produce. Quindi rende un testo più gradevole a chi legge, secondo l'autore, e non lo rende irriconoscibile, per sua stessa ammissione. La seconda parte è un cambiamento che conta per questo sistema: dalla 4.0.0 la skill può aggiungere un dettaglio che ritiene vero dove il testo è generico, cioè ha tolto la regola che le vietava di inventare. Su un documento che deve restare fedele a una fonte, come una scheda tecnica o un verbale, è un rischio, e la scheda del pacchetto lo dice. La terza parte è ciò che non è stato fatto: la misura su testi veri del proprietario, prima e dopo, non è stata eseguita.

Sul tenerla sempre attiva la risposta è no, e non per l'efficacia. Una skill sempre attiva paga il proprio testo a ogni sessione, anche in quelle che non scrivono prosa, e il template ha già il presidio che non costa contesto: `lint-prosa.py` del pacchetto `anti-slop`, deterministico, che `chiudi` esegue. La forma che il template propone resta quella: la regola di stile sempre attiva dice che cosa evitare, il controllo deterministico segnala, e la skill si invoca sul testo che lo merita.

`https://github.com/petergyang/no-ai-slop`, MIT, fa lo stesso lavoro di humanizer con una ventina di schemi e una modalità che elenca i passaggi senza riscrivere. Chiusura: archiviata come doppione di `humanizer` e di `anti-slop`. Resta un'idea da prendere, senza installare niente: la modalità di sola segnalazione è ciò che `lint-prosa.py` fa già, e l'elenco dei suoi schemi si può confrontare con quello del linter la prossima volta che lo si estende.

`https://github.com/ayghri/i-have-adhd`, MIT, impone uno stile di risposta: azione per prima, passi numerati, niente preamboli né chiusure, elenchi di cinque voci al massimo. Porta un hook di avvio che inietta l'intera skill in ogni sessione se l'utente crea un file di attivazione; lo script è stato letto, non scrive file e non usa la rete. Chiusura: archiviata. Contrasta con il recap a campi fissi che la regola `chat-non-e-memoria.md` chiede a ogni giro, e la parte utile esiste già nei comandi `/brief` e `/silent` del pacchetto `comandi-ragionamento`, che si invocano quando servono invece di valere sempre.

## Web design e animazione

`https://github.com/pbakaus/impeccable` è una voce di catalogo dal 2026-11-16. `https://github.com/remotion-dev/remotion`, 73.601 stelle, produce video scrivendoli come componenti React e ha skill per gli agenti. La licenza è il punto, ed è stata letta per intero: è gratuita per una persona, per un'organizzazione a scopo di lucro fino a tre dipendenti e per chi non ha scopo di lucro; ogni altra organizzazione deve comprare la licenza aziendale, e il testo avverte che con la versione 5 cambierà. Chiusura: osservazione, con una regola d'uso scritta qui perché non si perda: in un progetto personale del proprietario si può usare, in un progetto dell'organizzazione no finché non c'è una licenza. Per un video che non richiede codice, l'applicazione video della suite Craft resta la prima scelta. Google Stitch è un servizio di Google e non un repository: non è stato letto, e resta nominato senza giudizio.

## Voce

`https://github.com/kyutai-labs/pocket-tts`, MIT sul codice, 10.315 stelle, è una sintesi vocale che gira sul processore, con l'italiano fra le lingue e la clonazione di una voce da un campione. Le velocità dichiarate sono dell'autore, su una macchina che non è questa. La licenza dei pesi e delle singole voci non sta nel repository e non è stata letta. Su Linux l'installazione con pip porta con sé la versione di PyTorch per la scheda grafica, circa tre gigabyte, se non si indica l'indice per il solo processore; esistono binari senza Python. Chiusura: osservazione, candidata a diventare un motore in più del pacchetto `voicestudio` quando la licenza delle voci sarà stata letta e la qualità dell'italiano ascoltata. La clonazione si usa solo sulla propria voce o con un consenso scritto.

## Didattico

`https://github.com/tt-a1i/archify`, Apache-2.0, trasforma un'idea, un piano o una codebase in un diagramma interattivo dentro un file HTML autonomo. Fa ciò che fa `diagram-design`, già a catalogo, e si installa chiedendo all'agente di leggere un indirizzo esterno e di seguirne le istruzioni, che non sono state lette. Chiusura: archiviata come doppione, con la ragione scritta: fra due skill che producono lo stesso artefatto il template tiene quella che si installa con il gestore dei plugin.

## Sviluppo full-stack e Android

Per Android le due fonti sono complementari. `https://github.com/ionic-team/capacitor`, MIT, porta un'applicazione web dentro un'app nativa: è una dipendenza di progetto, e chi la sceglie la mette nel proprio `package.json`. `https://github.com/HQarroum/docker-android`, MIT, ultimo push di maggio 2026, è un emulatore Android in un contenitore, controllabile via rete: chiede l'accelerazione KVM, quindi una macchina Linux, come il mandato già diceva. Un avviso dalla lettura: il suo README pubblica la porta del debug Android su tutte le interfacce, e chi la espone fuori dalla macchina espone il dispositivo emulato senza autenticazione. Chiusura: osservazione. Non nasce un pacchetto oggi, perché nessun progetto del proprietario letto in questa passata dichiara Android; quando uno lo dichiarerà, la riga di catalogo si scrive con l'emulatore legato alla sola interfaccia locale.

`https://github.com/bendlang/bend`, Apache-2.0, è un linguaggio con un verificatore di dimostrazioni, proposto come modo di far controllare a una macchina le regole sul codice scritto da un agente. Le prestazioni che dichiara sono obiettivi, non misure, e il README contiene frasi rivolte all'agente che non sono state seguite. Chiusura: archiviata; non è uno strumento per i progetti di questo sistema.

Per Rust e Go il mandato chiedeva di cercare skill esistenti prima di scriverne. La ricerca ha dato due candidati che dichiarano di coprire un solo linguaggio e sono mantenuti: `https://github.com/morganlinton/BeautifulRust`, MIT, tre skill per scrivere, rivedere e portare codice Rust, e `https://github.com/samber/cc-skills-golang`, MIT, una raccolta per Go che copre linguaggio, prove, sicurezza e osservabilità. Il testo delle skill non è stato aperto, quindi restano candidati: entrano nel catalogo, accanto ai profili di stack, quando qualcuno le avrà lette, perché una skill cambia il comportamento dell'agente e non si propone sulla fiducia di una descrizione.

Tre voci di questo filone non sono fonti da leggere ma lavoro da fare nel template. Due sono state costruite il 2026-11-16: la lista dei controlli prima del rilascio è `controllo-rilascio.py`, descritta nel riferimento di `pipeline-app`, e il profilo Python prescrive ora ambiente separato, dipendenze bloccate e gli stessi controlli in locale e in CI. Resta aperta la terza, cioè la risposta sul mandare i log a una piattaforma che l'agente legge, che appartiene al pacchetto di osservabilità non ancora rilasciato. La prima passata sui progetti, in `docs/filone-stack-benchmark.md`, dà loro una base: uv con il file di blocco compare già in tre progetti, Ruff in tre.

## Sicurezza e auto-verifica

Le tre fonti stanno sotto la regola del filone della sicurezza: solo sui propri sistemi, e con un perimetro scritto prima. `https://github.com/hassan-algo/open-sesame`, MIT secondo il file di licenza, porta due skill per Claude Code che guidano una prova di penetrazione su un'applicazione web e su una rete. `https://github.com/usestrix/strix`, Apache-2.0, è uno strumento che conduce la prova da sé con agenti, in un contenitore, e ha una piattaforma gestita che carica il codice dopo una conferma. In entrambi il limite del bersaglio è affidato alle istruzioni date al modello e non a un controllo tecnico, e questo decide la chiusura: osservazione dentro `docs/filone-cybersecurity.md`, da provare soltanto nel laboratorio, contro una macchina propria e isolata, mai da un progetto dell'organizzazione senza un'autorizzazione scritta.

`https://github.com/anthropics/oss-scanner`, Apache-2.0, non è uno strumento locale: è l'iscrizione a un servizio che costruisce un progetto open source su macchine del servizio, lo analizza e manda i risultati per posta, con rapporti generati da un modello e non rivisti da una persona, per dichiarazione del README. Vale solo per progetti pubblici e manda fuori il codice, che in quel caso è già pubblico. Chiusura: osservazione. Per la richiesta del mandato, controllare gli strumenti che il template adotta, non serve: quelli sono di altri, e li può iscrivere solo chi li mantiene.

## Laboratorio di casa

Tre modi di filtrare il DNS, tutti servizi sempre accesi sulla propria rete. `https://github.com/s60sc/ESP32_AdBlocker`, AGPL-3.0, lo fa su un microcontrollore; `https://github.com/AdguardTeam/AdGuardHome`, GPL-3.0, e `https://github.com/pi-hole/pi-hole`, che il file di licenza dichiara EUPL 1.2, lo fanno su una macchina Linux. Il README di pi-hole sconsiglia esso stesso l'installazione con lo script eseguito dalla rete. Non sono strumenti del template: sono scelte del progetto del laboratorio, che ha già ricevuto gli appunti sul DNS il 2026-11-12. Chiusura: osservazione. La lettura è stata consegnata il 2026-11-16 al livello privato del progetto del laboratorio, con un confronto fra i tre e l'avvertenza che un filtro DNS fermo è un guasto di rete. Le liste di blocco, lo strumento di copia per Windows e quello per collegare due macchine senza porte aperte non sono stati riletti in questa passata.

## Trading

`https://github.com/shiyu-coder/Kronos`, MIT, è una famiglia di modelli addestrati sulle serie di candele dei mercati; il suo README dice che l'esempio di addestramento non è un sistema pronto per operare, e non riporta rendimenti. `https://github.com/Jakeschincariol/day-trader-skill`, MIT, sono undici skill per Claude Code che leggono grafici e notizie da fonti gratuite e non ufficiali, simulano e, con le chiavi di un intermediario, mandano ordini veri. Chiusura: osservazione, con il vincolo del piano: qualunque prova resta su un conto simulato, e le chiavi di un conto reale non entrano in una sessione. Il progetto del proprietario che fa trading ha già nelle proprie schede il metodo corretto, cioè taratura e verifica su periodi separati e un periodo senza conseguenze prima dell'uso vero.

## Ricerca, SEO, curriculum

`https://github.com/lfnovo/open-notebook`, MIT, è un taccuino di ricerca da ospitare in proprio, che fa ciò che fa NotebookLM con il fornitore di modello che si sceglie, anche locale. È la risposta per un corpus che non può andare a un servizio esterno, e sta accanto a `notebooklm-bridge`. Chiusura: osservazione, da provare la prima volta che un progetto ha quel vincolo; chiede un servizio in un contenitore. Gli indici e le mappe di articoli indicati dal mandato sono siti e non sono stati riletti.

`https://github.com/every-app/open-seo`, MIT, è uno strumento SEO da ospitare con un server MCP; i dati vengono da un servizio a consumo che si paga a parte. Chiusura: osservazione, da proporre al solo progetto del sito, con il costo del servizio di dati detto prima. `https://github.com/ai-job-search-dev/ai-job-search`, MIT, è un impianto per la ricerca di lavoro costruito su Claude Code. Manda il profilo e il curriculum al modello, e il suo README contiene un testo rivolto all'agente che chiede di copiare ed eseguire codice da un altro repository dopo una conferma: non è stato seguito. Chiusura: osservazione, da proporre al solo progetto del curriculum e solo dopo aver letto quel codice.

## Prompt efficaci e guide

`https://github.com/elder-plinius/cl4r1t4s`, AGPL-3.0, raccoglie testi che presenta come istruzioni di sistema trapelate di molti prodotti. La provenienza non è verificabile, e il README contiene un blocco scritto per essere eseguito da un modello che lo legge, che chiede di rivelare le proprie istruzioni: è stato riconosciuto come tale e non seguito. Chiusura: archiviata. Se un giorno serve studiare come è scritto un prompt di sistema, si legge la documentazione pubblica dei fornitori, e un file di quella raccolta si apre solo come dato, uno alla volta, mai dandone l'intero repository a un agente.

`https://github.com/Cranot/claude-code-guide`, senza licenza, dichiara un aggiornamento ogni due giorni e ha l'ultimo push a luglio. Chiusura: archiviata; la fonte per le opzioni del client è la documentazione ufficiale, che il pacchetto `claude-code-handoff` e il filone del nativo leggono direttamente.

## Che cosa resta aperto in questo documento

Tutte le fonti del mandato che sono repository sono state lette almeno nel README e hanno una chiusura. Restano aperte tre cose di natura diversa. Le pagine che non sono repository, cioè gli indici di articoli, il servizio di interfacce di Google, l'articolo sul filtro DNS e le liste di blocco, sono nel registro delle fonti e non sono state rilette. Le voci che sono lavoro da fare nel template e non fonti da giudicare: le prove di humanizer su testi veri. L'esportazione di una chat fra due date con filtri, che il mandato chiedeva per `community-sources`, esisteva già: `read-chat-export.py` ha `--since`, `--until`, `--grep` e `--min-length`, verificato il 2026-11-16 leggendone le opzioni. E la prova dal vero di ciò che è entrato nel catalogo, che spetta al primo progetto che lo usa.

<!-- legami-filoni: inizio. Blocco generato da legami-filoni.py dai dati di docs/filoni.json: si corregge là, non qui. -->
## Legami

### Diagrammi e reti: diagrammi-e-reti

Questo filone, `diagrammi-e-reti`, sta nell'[indice dei filoni](FILONI.md) con stato *chiuso*. Settore di destinazione: Artefatti visivi e documentali.

Pacchetti: [drawio-skill](../.claude/templates/PACKAGES.md), [diagram-design](../.claude/templates/PACKAGES.md).

### Modellazione 3D e CAD: modellazione-3d-e-cad

Questo filone, `modellazione-3d-e-cad`, sta nell'[indice dei filoni](FILONI.md) con stato *chiuso*. Settore di destinazione: Artefatti visivi e documentali.

Pacchetti: [blender-skills](../.claude/templates/PACKAGES.md), [anatomy](../.claude/templates/PACKAGES.md), [craft-apps](../.claude/templates/craft-apps/README.md). Skill: [craft-apps](../.claude/skills/craft-apps/SKILL.md).

### Documenti e fiscale: documenti-e-fiscale

Questo filone, `documenti-e-fiscale`, sta nell'[indice dei filoni](FILONI.md) con stato *osservazione*. Settore di destinazione: Artefatti visivi e documentali.

Pacchetti: [craft-apps](../.claude/templates/craft-apps/README.md). Skill: [craft-apps](../.claude/skills/craft-apps/SKILL.md). Regole: [documenti-personali](../.claude/rules/documenti-personali.md).

### Scrittura: scrittura

Questo filone, `scrittura`, sta nell'[indice dei filoni](FILONI.md) con stato *chiuso*. Settore di destinazione: Scrittura, documentazione e tipografia.

Pacchetti: [anti-slop](../.claude/templates/anti-slop/README.md), [humanizer](../.claude/templates/PACKAGES.md).

Filoni dello stesso settore: [filone-memoria-e-vault.md](filone-memoria-e-vault.md).

### Web design e animazione: web-design-e-animazione

Questo filone, `web-design-e-animazione`, sta nell'[indice dei filoni](FILONI.md) con stato *chiuso*. Settore di destinazione: Artefatti visivi e documentali.

Pacchetti: [impeccable](../.claude/templates/PACKAGES.md).

### Didattico: diagrammi-interattivi

Questo filone, `diagrammi-interattivi`, sta nell'[indice dei filoni](FILONI.md) con stato *chiuso*. Settore di destinazione: Apprendimento guidato.

Pacchetti: [diagram-design](../.claude/templates/PACKAGES.md).

### Sviluppo full-stack e Android: full-stack-e-android

Questo filone, `full-stack-e-android`, sta nell'[indice dei filoni](FILONI.md) con stato *aperto*. Settore di destinazione: Sviluppo, qualità e revisione del codice.

Pacchetti: [pipeline-app](../.claude/templates/PACKAGES.md), [stack-profiles](../.claude/templates/stack-profiles/README.md). Skill: [pipeline-app](../.claude/skills/pipeline-app/SKILL.md). Strumenti: [controllo-rilascio.py](../.claude/templates/tools/controllo-rilascio.py).

Filoni dello stesso settore: [piano-potenziamento-2026-11.md](piano-potenziamento-2026-11.md), [filone-frontend-non-generico.md](filone-frontend-non-generico.md), [filone-seo-per-siti.md](filone-seo-per-siti.md), [filone-sviluppo-google.md](filone-sviluppo-google.md).

### Prompt efficaci: prompt-efficaci

Questo filone, `prompt-efficaci`, sta nell'[indice dei filoni](FILONI.md) con stato *chiuso*. Settore di destinazione: nessuno (nessuno: osservazione).

### Laboratorio di casa: laboratorio-di-casa

Questo filone, `laboratorio-di-casa`, sta nell'[indice dei filoni](FILONI.md) con stato *osservazione*. Settore di destinazione: Macchine e continuità operativa.

Filoni dello stesso settore: [progetto-pacchetto-linux-observability.md](progetto-pacchetto-linux-observability.md), [filone-prima-installazione-windows.md](filone-prima-installazione-windows.md), [filone-microcontrollori-e-microserver.md](filone-microcontrollori-e-microserver.md).

### Trading: trading

Questo filone, `trading`, sta nell'[indice dei filoni](FILONI.md) con stato *osservazione*. Settore di destinazione: nessuno (nessuno: osservazione).

### Ricerca, SEO, curriculum, voce: ricerca-seo-curriculum-voce

Questo filone, `ricerca-seo-curriculum-voce`, sta nell'[indice dei filoni](FILONI.md) con stato *osservazione*. Settore di destinazione: Fonti, ricerca e corpus documentali; Voce, audio e trascrizione.

Pacchetti: [notebooklm-bridge](../.claude/templates/notebooklm-bridge/README.md), [voicestudio](../.claude/templates/voicestudio/README.md).

Filoni dello stesso settore: [proposta-motore-lettura-ancorata.md](proposta-motore-lettura-ancorata.md), [filone-scrittura-accademica.md](filone-scrittura-accademica.md).
<!-- legami-filoni: fine -->
