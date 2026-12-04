# Filone: gestione dei progetti per finestra temporale

> Aperto il 2026-12-04 su mandato del proprietario, da un progetto istanziato che tiene un calendario di scadenze con il pacchetto `alignment`. Settore di destinazione: Fondamenta e igiene del progetto. Chiuso nello stesso giorno come voce di catalogo, `finestra-temporale`.

## Il mandato

Il proprietario lavorava già così in un progetto istanziato. A ogni giro l'agente gli mostrava le scadenze delle quattro settimane successive, una settimana per volta, insieme alle voci già scadute. Gli proponeva un ordine di priorità, e lui lo confermava o lo correggeva. Poi si affrontava una cosa per volta. Ha chiesto di farne un metodo del template, con due condizioni. La prima è la parità fra Claude Code e Codex, con un comportamento idempotente: rilanciare non deve duplicare né cambiare niente. La seconda è che la vista sia una scelta del progetto: un progetto la adotta o non la adotta, perché non tutti i progetti vivono di scadenze.

## Che cosa esisteva già

Nel template due pacchetti toccano lo stesso terreno, senza coprirlo. `alignment` tiene il calendario in `data/scadenze.json` e ne stampa le voci a ogni avvio. Le mostra però come un elenco piatto, ordinato per data, e non registra quali priorità il proprietario ha confermato: al giro successivo il menu si ricalcola da zero e la conferma resta in chat. `roadmap` dice che cosa resta da fare, ma lo ordina per costo e non per data, e le voci gli arrivano da un file dati suo. Il pacchetto nuovo legge il calendario di `alignment` così com'è e non duplica `roadmap`.

## Che cosa c'è fuori, letto il 2026-12-04

Ho cercato skill open source di pianificazione per Claude Code e per Codex. Nessuna unisce scadenze per settimana e priorità confermate da una persona, ma alcune coprono una parte del problema.
- La skill `weekly-plan` di seabbs assegna un peso a ogni compito, con il punteggio più alto per una scadenza esterna, e scrive un piano datato in un file ([skills.sh](https://skills.sh/seabbs/skills/weekly-plan)).
- `ctx-planning` produce piani giornalieri e settimanali a partire dal backlog, con limiti al lavoro in corso ([openskillindex](https://openskillindex.com/skills/majiayu000-claude-skill-registry-ctx-planning)).
- La raccolta di britt ha una skill di pianificazione delle tempistiche, che genera diagrammi di Gantt in Mermaid ([britt/claude-code-skills](https://britt.github.io/claude-code-skills/skills/timeline-planning)).
- Per Codex esiste un port di skill di progetto, con milestone e sincronizzazione dello stato del progetto, legato alle issue di GitHub ([troykelly/codex-skills](https://cdn.jsdelivr.net/gh/troykelly/codex-skills@main/README.md)).
- Codex scopre le skill di progetto in `.agents/skills/` ([documentazione Codex](https://developers.openai.com/codex/skills)), lo stesso meccanismo che il template già usa con gli adattatori.

Nessuna si adotta così com'è: presuppongono un backlog, un sistema di issue o un'agenda che il template non ha, mentre il calendario c'è già. Su richiesta del proprietario, però, da ciascuna si è preso il pezzo migliore, riscritto nello strumento del pacchetto e non copiato. Testi e licenze sono stati letti dai repository GitHub il 2026-12-04.
- Da `weekly-plan` (licenza MIT): il punteggio di priorità, cioè +3 se sblocca altro lavoro, +3 per una scadenza esterna, +2 per una chiusura rapida, +1 se chiesta da altri; e la divisione della proposta in tre gruppi, da fare, da fare se c'è tempo, può aspettare.
- Da `ctx-planning` (licenza MIT, letta dalla copia archiviata nel registro): il limite delle cose in corso, il riporto di ciò che slitta da un giro al successivo e lo spareggio a parità di priorità.
- Da `timeline-planning` (licenza MIT): le dipendenze fra voci, per cui una voce bloccata non entra fra le cose in corso; il diagramma Mermaid; e la cautela di non mettere i due punti nelle etichette, che rompono il diagramma.
- Da `milestone-management` (nessuna licenza dichiarata, quindi solo l'idea e nessun testo): lo stato «a rischio» di ciò che si avvicina senza una decisione, e lo slittamento reso visibile invece di essere taciuto.

A questo si aggiunge la richiesta del proprietario sulla modularità: ogni progetto sceglie quante settimane guardare e quante cose tenere in corso, e la finestra si aggiorna a ogni ripresa con `riprendi`, in Claude Code come in Codex.

## La decisione

Si crea il pacchetto `finestra-temporale`, facoltativo e proposto dal gate solo a un progetto che ha `data/scadenze.json`. Contiene due pezzi.

Il primo è uno strumento deterministico, `finestra.py`. Legge il calendario, salta le voci con il campo `chiusa`, e stampa prima le voci scadute e poi le settimane, dal lunedì alla domenica, a partire da quella corrente. Quante settimane e quante cose in corso lo dice la configurazione del progetto, `.claude/finestra-temporale.json`; senza, valgono quattro e cinque. Ha una forma breve di una riga, che `riprendi` mette nel recap, e una resa come diagramma Mermaid. Accanto alle voci segna le priorità già confermate. Con `--conferma` scrive in `data/priorita.json` l'ordine confermato, con data e ora prese dall'orologio di sistema. Se l'ordine è lo stesso già registrato non riscrive niente, e così l'idempotenza riguarda anche la data. Un identificativo sconosciuto lo ferma senza scrivere. Ogni voce aperta della finestra che non sta fra le confermate esce come «da decidere», perché è lì che una conferma vecchia smette di bastare.

Il secondo pezzo è la skill `finestra-temporale`, che a fine giro esegue lo strumento, presenta la vista, propone un ordine con la ragione di ciascuna posizione e registra la conferma del proprietario. Codex la riceve con l'adattatore generato dal template e vede gli stessi file, che sono il solo stato: per questo il comportamento è uguale nei due client.

Il progetto che adotta il pacchetto dichiara nel proprio `CLAUDE.md` una riga che aggiunge al recap il campo «Finestra», fra «In sospeso» e «Prossimo passo», come la regola del recap consente. Il pacchetto non porta regole sempre attive e non pesa sull'avvio della sessione.

## Che cosa resta fuori

Resta fuori la vista unica di più progetti. Si potrà costruire sopra lo stesso strumento, passandogli più calendari, quando un progetto che fa da centro la chiederà davvero. Restano fuori anche i calendari esterni e le issue di GitHub, che il template non presuppone.
