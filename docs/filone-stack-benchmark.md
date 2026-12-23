# Filone: stack full-stack collaudati come benchmark tecnico

> Aperto il 2026-10-16 su richiesta del proprietario. L'idea: i progetti che il template ha già allineato e che funzionano sono un corpus di soluzioni provate, e da essi si astraggono le scelte di stack e di gestione del version control che il template può proporre a un progetto nuovo, con alle spalle un benchmark tecnico reale invece di una preferenza. Stato: idea registrata, studio da impostare, nessuna lezione ancora estratta. Indice dei filoni in `docs/FILONI.md`.

## Il mandato

Il proprietario sviluppa stack reali e li fa funzionare, per esempio Neon con l'adattatore di base dati in un progetto reale, e vuole che il template impari da ciò che è già collaudato. La regola che governa il filone è netta: un progetto diventa benchmark tecnico solo se una cosa è collaudata e funziona per risolvere un problema simile. Non basta che un progetto usi una tecnologia; deve averla fatta funzionare per un problema che un progetto nuovo riconoscerebbe come il proprio. Da quei progetti si astraggono due cose distinte: la soluzione di stack, cioè quali componenti open source e tecnologicamente adatti risolvono un certo scopo, e la gestione del version control di quello stack, cioè come si tengono separati ambienti, segreti, migrazioni e rilasci.

## Dove sta il corpus, e come lo si guarda

Il corpus sono i progetti che `.claude/templates/tools/allinea-tutti.ps1` già raggiunge: il template ne conosce l'elenco perché li allinea, quindi lo studio parte da lì e non da una ricerca a mano. Lo studio è una passata di sola lettura su quei progetti che, per ciascuno, legge lo stack dichiarato nelle schede di contesto, in particolare `STACK.md` e `deployment.md`, e la forma del version control, cioè la separazione fra test e produzione, la gestione dei segreti e il flusso di rilascio. È lavoro meccanico e verificabile, quindi si delega a un subagent per progetto o a un lotto, secondo `token-economy.md`, e il suo esito è uno stato su disco e non una risposta in chat.

Il filtro del benchmark si applica dopo la raccolta, non durante: si raccoglie che cosa ogni progetto usa, poi si tiene solo ciò che è collaudato, dove il collaudo si legge dallo stato del progetto e non si assume. Un progetto che dichiara uno stack ma lo ha lasciato a metà non è un benchmark; lo diventa quando la sua scheda e la sua storia dicono che quello stack regge in produzione. Questo è il punto in cui il filone si lega alla regola sull'onestà del contenuto: collaudato è un'affermazione verificabile, e si verifica sul progetto prima di promuoverlo a benchmark del template.

## Che cosa produce

Due uscite. La prima è un arricchimento del pacchetto `stack-profiles`, che già descrive stack ricorrenti: ogni profilo guadagna un benchmark, cioè il progetto reale in cui quello stack è stato fatto funzionare, con la forma del suo version control. Quando il gate propone un profilo a un progetto nuovo, non propone più una preferenza ma una soluzione con una prova alle spalle. La seconda è una raccolta di lezioni di gestione del version control per stack, per esempio come si gestiscono le migrazioni di una base di dati serverless come Neon fra ambiente di test e produzione, che vive accanto alla skill `separazione-ambienti` e la rende concreta su tecnologie precise invece che in astratto.

Il primo caso da studiare, indicato dal proprietario, è Neon con l'adattatore di base dati in un progetto reale, quando sarà collaudato. Finché non lo è, resta un candidato e non un benchmark, ed è la prova che la regola del filone funziona: si aspetta il collaudo prima di astrarre.

## Perché è un filone e non subito un pacchetto

Manca ancora lo studio che estrae le lezioni, e manca la prova che i progetti allineati abbiano stack abbastanza simili fra loro da produrre profili riusabili invece di un elenco di casi unici. Il filone si chiude, diventando un arricchimento di `stack-profiles` e una raccolta di lezioni, quando una prima passata sui progetti allineati avrà prodotto almeno due profili con un benchmark reale e collaudato ciascuno. Prima di allora è un'idea registrata, non una capacità del template.

## La prima passata, 2026-11-16

È la passata di sola lettura che questo documento prevedeva, allargata ai quattro studi del mandato di novembre. Perimetro: trentotto progetti locali sui due dischi della macchina di sviluppo, quelli che l'allineamento raggiunge e che hanno una scheda di stack. Per ciascuno due subagent hanno letto le tre schede `STACK.md`, `deployment.md` e `dev-testing.md`, i manifest in radice e i nomi delle cartelle di primo livello, e nient'altro: nessun documento, nessun dato. Due limiti pesano sui numeri. Per i ventisei progetti di un disco le schede sono state lette solo nel primo tratto, circa milletrecento caratteri, quindi ciò che una scheda dichiara più in basso manca; per i dodici dell'altro sono state lette per intero. E i progetti dentro le macchine virtuali non sono stati letti. I record grezzi stanno nel livello privato del template.

### Primo studio: gli stack, e quali sono collaudati

Le combinazioni che ricorrono, contate sui manifest e sulle schede: Python con pytest in undici progetti, Docker in sette, LaTeX con una distribuzione minima e un elenco di pacchetti in cinque, Python accanto a PowerShell in cinque, FastAPI in cinque, TypeScript con Vitest in quattro. Sono ricorrenze d'uso, non benchmark.

Il filtro del benchmark, cioè che cosa una scheda dichiara funzionante in produzione, lascia passare molto meno. Sette progetti dichiarano qualcosa in esercizio, e sono quasi tutti strumenti operativi: script e servizi Python o PowerShell che girano come lavori programmati su una postazione o su una macchina virtuale. Nessuno dei progetti con uno stack web completo, cioè applicazione, base di dati e adattatore, dichiara un ambiente di produzione attivo nel tratto letto: uno scrive che il deploy pubblico non esiste ancora, un altro che la produzione non ha dati reali. Il caso che il proprietario aveva indicato come primo, l'adattatore di base dati, non risulta quindi ancora collaudato nei progetti letti, e resta un candidato come questo documento prevedeva.

Ne esce un solo profilo con un benchmark reale: lo strumento operativo programmato. E il benchmark porta con sé la sua lezione, perché due dei progetti che lo dichiarano in esercizio registrano un silenzio di settimane che nessun errore ha segnalato, in un caso perché il lavoro programmato aveva smesso di partire. È il caso che la norma `prove-che-misurano` descrive già nella sezione sul lavoro programmato che non parte; qui diventa una prescrizione di profilo: chi propone questo stack propone insieme il controllo che l'ultimo risultato utile sia recente, non solo che l'ultima esecuzione sia riuscita.

Il criterio di chiusura del filone, due profili con un benchmark collaudato ciascuno, non è raggiunto: ce n'è uno. Il filone resta aperto, e la prossima passata ha senso quando un progetto web avrà una produzione attiva, oppure leggendo i progetti nelle macchine virtuali, dove gira ciò che è davvero in esercizio.

### Secondo studio: come sono separati prova e produzione

Su trentotto progetti: undici hanno un solo ambiente che è anche quello d'uso; undici non hanno un rilascio, perché sono documentazione, studio o strumenti lanciati a mano; cinque dichiarano due ambienti, di cui uno solo con prova e produzione entrambe attive su un server; tre pubblicano da locale a un servizio gestito senza ambiente intermedio; uno ha gli ambienti previsti e non creati; sette non lo dichiarano, quasi sempre perché la scheda è vuota. La forma con due ambienti veri, che è quella su cui la norma `separazione-ambienti` spende più testo, è la meno frequente. La norma non cambia, perché copre già il caso dell'ambiente unico, ma il gate ne tiene conto: a un progetto con un solo ambiente si propone prima il presidio che gli serve, cioè una copia di ripristino provata e un modo di tornare indietro, e la separazione solo quando il progetto ha utenti.

### Terzo studio: come sono organizzate le cartelle

Le cartelle di primo livello che ricorrono: `tools` in trentotto progetti su trentotto, `_notes` in trentasei, `scripts` in diciotto, `docs` in diciotto, `tests` in tredici, `src` in almeno dieci, `data` in otto. Il segnale di frammentazione più netto sta nella seconda e nella terza riga: in diciotto progetti convivono `tools` e `scripts`, due cartelle per la stessa funzione. Non è disordine, è la conseguenza di una scelta del template: gli strumenti che l'allineamento consegna vanno in `tools`, e ciò che il progetto scrive da sé è finito in `scripts` per non mescolarsi. La convenzione va quindi detta invece di lasciarla dedurre, ed è questa: `tools` contiene ciò che arriva dal template e lo strumento di allineamento può sovrascrivere, `scripts` contiene ciò che è del progetto. Un progetto che mette i propri script in `tools` li espone alla passata.

Il secondo segnale riguarda le schede e non le cartelle: nove progetti su trentotto hanno almeno una scheda di contesto che porta ancora il testo del modello, e cinque le hanno tutte vuote. Una scheda vuota con l'ancora a posto passava ogni controllo. Da oggi `verifica-schede.py` le elenca come «da popolare», senza fermare la chiusura.

La skill che tenga la documentazione poco frammentata, chiesta nel filone della memoria, ha ora la sua base: i nomi ricorrenti qui sopra sono la struttura che i progetti hanno già scelto, e una skill che la proponga non deve inventarne un'altra.

### Quarto studio: il metodo di chi misura

Tre progetti conducono misure, e dai loro metodi si ricavano tre pratiche che valgono oltre il caso. La prima è separare il campione su cui si regola da quello su cui si giudica, e dichiarare le due finestre prima di guardare il risultato: un progetto lo fa con un periodo di taratura e uno successivo di verifica, più un periodo di prova senza conseguenze prima dell'uso vero. La seconda è avere un terzo esito: un progetto che confronta una lettura automatica con una trascrizione già verificata conta gli uguali, i diversi e i non letti, e sono i non letti a dire quanto ci si può fidare della percentuale. La terza è negativa: un progetto ha uno script di benchmark e nessuna scheda che dichiari campione, ripetizioni e metrica, quindi il suo numero non si può ripetere. Le prime due stanno già, in altre parole, nella norma `prove-che-misurano`; la terza è la regola sull'onestà delle misure di `interaction-style.md`. Non nasce una norma nuova: nasce la conferma che i progetti che misurano bene fanno ciò che le norme chiedono.

<!-- legami-filoni: inizio. Blocco generato da legami-filoni.py dai dati di docs/filoni.json: si corregge là, non qui. -->
## Legami

Questo filone, `stack-benchmark`, sta nell'[indice dei filoni](FILONI.md) con stato *aperto*. Settore di destinazione: Fondamenta e igiene del progetto.

Pacchetti: [stack-profiles](../.claude/templates/stack-profiles/README.md). Skill: [prove-che-misurano](../.claude/skills/prove-che-misurano/SKILL.md). Strumenti: [allinea-tutti.ps1](../.claude/templates/tools/allinea-tutti.ps1).

Filoni dello stesso settore: [filone-memoria-e-vault.md](filone-memoria-e-vault.md), [filone-setup-del-client.md](filone-setup-del-client.md), [filone-nativo-prima-dello-scritto.md](filone-nativo-prima-dello-scritto.md).
<!-- legami-filoni: fine -->
