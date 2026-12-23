# Filone: strumenti e percorso per l'assessment di sicurezza

> Aperto il 2026-10-16 su richiesta del proprietario, per la valutazione di sicurezza dei propri sistemi con strumenti open source e per scopi etici. Stato: censite sette famiglie di strumenti, percorso di studio ricostruito, due raccolte lette, nessuno strumento di assessment provato; gitleaks, per i segreti nei repository, installato e provato il 2026-12-04; per la funzione *Govern* il pacchetto `grc-skills`, catalogato il 2026-10-27. Tabelle per famiglia in `docs/filone-cybersecurity-censimento.md`; indice dei filoni in `docs/FILONI.md`.

## Il mandato e il suo perimetro

Il proprietario chiede una linea completa per la sicurezza informatica fatta in proprio: poter fare da sé il *vulnerability assessment*[^1] delle proprie macchine e delle proprie reti senza dipendere da prodotti commerciali come Nessus, e diventare esperto della materia seguendo un percorso di studio riconosciuto. Il perimetro è l'assessment di sistemi propri o di sistemi su cui si ha un'autorizzazione scritta di chi li possiede, e ogni strumento del filone si valuta da questo punto di vista: che cosa permette di vedere di un sistema che si amministra, con quale rischio per quel sistema e con quali dati che escono dalla macchina.

Il template ha già strumenti di sicurezza sparsi in settori pensati per altro, cioè la regola sui permessi e il sandbox, il pacchetto `anonymization` e la revisione di sicurezza del codice. Mancava un settore riconosciuto da un progetto il cui obiettivo sia l'assessment stesso, ed è ciò che il filone costruisce.

## Il kit, in quattro livelli

Il censimento del 2026-10-16 copre sei famiglie in cinquanta righe, di cui quarantacinque strumenti o fonti e cinque schede di telemetria su scanner già censiti; le tabelle stanno nell'allegato. Da esse si ricava un kit a livelli, dove ogni livello risponde a una domanda diversa e si aggiunge solo quando il precedente funziona. Le scelte sono mie, fatte sulle fonti lette e non ancora su prove.

Il primo livello risponde alla domanda «che cosa c'è e che cosa è noto come vulnerabile». Nmap fa l'inventario della rete, sapendo che la sua licenza non è OSI e va bene per uso interno; Greenbone Community Edition fa la scansione ampia con report e storico, ed è l'alternativa aperta a Nessus, nata nel 2005 dal fork dell'ultima versione aperta di Nessus; Nuclei fa le verifiche mirate e ripetibili, che si rilanciano dopo ogni correzione. Per gli host Linux amministrati si aggiungono Vuls e OpenSCAP, che guardano dall'interno con credenziali, e per il software sviluppato OSV-Scanner in modalità offline.

Il secondo livello risponde alla domanda «da che cosa comincio a correggere». I risultati si ordinano con tre file scaricabili e confrontabili in locale: CISA KEV per sapere che cosa è già sfruttato, EPSS per la probabilità di sfruttamento, CVSS da NVD per la gravità. Uno strumento minimo che incroci l'uscita degli scanner con questi tre file è il primo pezzo di codice che il pacchetto dovrà avere, ed è lavoro deterministico, da script e non da modello.

Il terzo livello risponde alla domanda «la macchina è configurata bene». Su Windows si misura con HardeningKitty in sola verifica confrontato con le baseline del Microsoft Security Compliance Toolkit, e si dà alla macchina una memoria di ciò che accade con Sysmon e la configurazione `sysmon-modular`. Su Linux lo fanno Lynis e OpenSCAP.

Il quarto livello risponde alla domanda «che cosa è successo». Hayabusa e Chainsaw leggono i log eventi di Windows con le regole Sigma senza mandare dati fuori; Wazuh diventa la vista centrale quando le macchine sono più d'una; Velociraptor, Autopsy e Volatility 3 servono quando un incidente va ricostruito su disco o in memoria.

## Il percorso di studio

Il riferimento chiesto dal proprietario è la roadmap di `roadmap.sh/cyber-security`, letta il 2026-10-16 dal suo file strutturato pubblico, 373 nodi. Il contenuto è protetto da diritto d'autore e ne è consentito l'uso personale, non la ripubblicazione: qui se ne riporta l'ordine con parole proprie e si rimanda al sito per il resto. Il percorso va dalle competenze IT di base ai sistemi operativi, poi alle reti, alle competenze di sicurezza, al cloud e alla programmazione, e chiude con l'aggiornamento continuo; ai lati elenca le certificazioni, da CompTIA Security+ a CISSP, e le piattaforme di esercitazione.

Il filone lega il percorso al kit, perché la competenza si costruisce usando gli strumenti su un laboratorio proprio e non leggendo. Il laboratorio è una rete di macchine virtuali su questa macchina, che ha 128 GB di RAM e WSL2 con Docker: una macchina Windows e una Linux da valutare, Greenbone in container, e applicazioni volutamente vulnerabili installate solo dentro quella rete isolata. Ogni tappa della roadmap si chiude con un esercizio sul laboratorio che produce un rapporto nel formato del pacchetto: le reti con l'inventario di Nmap, le competenze di sicurezza con una scansione Greenbone e la sua lettura in priorità, l'hardening con HardeningKitty prima e dopo, il rilevamento con Sysmon e Hayabusa su un evento provocato apposta, l'analisi forense con Autopsy su un'immagine della macchina di laboratorio. Le piattaforme di esercitazione citate dalla roadmap, come TryHackMe, HackTheBox e picoCTF, vanno lette nei loro termini d'uso prima di consigliarle; l'ordine in cui inserirle nel percorso non è ancora deciso.

## Le due raccolte di studio

`CyberSaiyanIT/rhc2026-resources` raccoglie i materiali di RomHack Camp 2026, 27 cartelle lette il 2026-10-16 nei loro README e non nelle slide. Nessuna licenza è dichiarata, né nella radice né nelle cartelle, quindi il materiale si studia e non si riusa senza chiedere all'autore. Quasi tutte le cartelle contengono solo le slide. Per l'assessment e la difesa dei propri sistemi i cinque interventi più pertinenti, scelti dagli abstract, sono `stupid-sexy-bearer-tokens`, sul furto di token di sessione e la loro protezione con DPoP; `developers-under-attack`, sulla protezione di credenziali e catene di sviluppo; `argus-sbom-guard`, sulla gestione delle vulnerabilità a partire dalle distinte dei componenti; `chain-reaction`, su come risultati di basso rischio si combinano, utile a dare la priorità giusta ai ritrovamenti; e `meethack`, l'unico con un laboratorio pratico sulle pipeline CI/CD, da usare in locale dopo aver letto la licenza dei repository esterni che cita. Meritano una lettura anche `systemd-sandboxing-in-debian`, per il contenimento dei servizi Linux, e `codice-python-sicuro`, per l'analisi statica.

`s4ntrx/Cybersecurity-Threats-Guide`, licenza MIT, è una guida in sei categorie con script Python di rilevamento e prevenzione; si dichiara in fase iniziale e i suoi script che toccano il sistema non sono stati eseguiti nemmeno dall'autore. Serve come indice degli argomenti, non come strumento.

## La funzione Govern: le skill di conformità

Il percorso di studio tratta la funzione *Govern* del NIST CSF come un settore di documenti e non di strumenti, con NIS2 e ISO 27001 come riferimenti normativi. Il 2026-10-27 il proprietario ha chiesto di portare nel template, come strumento di progetto per ogni sviluppo che tocchi la conformità, la raccolta `Sushegaad/Claude-Skills-Governance-Risk-and-Compliance`: trentasei skill, una per norma, licenza MIT, aggiornata ogni mese con una release. È il primo pezzo di questo filone che diventa pacchetto, `grc-skills` nel settore «Sicurezza informatica e assessment», e salta la coda degli strumenti di assessment perché le quattro domande di `docs/FILONI.md` hanno già risposta: che cosa fa si legge nei `SKILL.md`, che sono testo e non programmi; il trigger è un progetto che produce documentazione di conformità; il costo è la licenza MIT, nessuna dipendenza, nessun dato che esce e la descrizione di ogni skill istanziata nel carico di avvio; si toglie cancellando la cartella della skill.

La decisione che conta è come seguire una fonte che cambia ogni mese. Rimandare a monte, come fa `scientific-skills`, lascerebbe a ogni progetto il compito di accorgersi della release, cioè a nessuno. Il pacchetto tiene invece nel template una copia bloccata a una release di nove skill scelte per un'organizzazione europea, e il segnale della release nuova arriva da `fonti-a-monte.py controlla`; lo strumento del pacchetto ricopia, elenca i cambi e scansiona il testo, e l'allineamento porta la copia nei progetti che hanno istanziato quelle skill. La scheda è `.claude/templates/grc-skills/README.md`.

Ciò che non è verificato: il benchmark dell'89 per cento contro il 55 è dell'autore, sui suoi casi; delle nove skill copiate è stato letto per intero solo il `SKILL.md` di ISO 27001, mentre le altre sono passate dalla scansione e non dalla lettura; nessuna è stata ancora provata su un caso reale. Il primo caso reale è la verifica degli artefatti ISO 27001 di un progetto di documentazione di rete, il cui esito si riporta qui.

## Vincoli che valgono fin da ora

Si valutano soltanto sistemi propri o sistemi per cui si ha un'autorizzazione scritta di chi li possiede, e una rete aziendale non è propria anche quando ci si lavora ogni giorno: serve l'autorizzazione di chi la amministra. Una scansione attiva può rallentare o fermare un servizio, quindi la prima corsa su un sistema reale si fa in una finestra concordata e con le opzioni meno invasive. Gli strumenti si installano nel laboratorio, in macchine virtuali o container, e non sulla macchina che ospita i repository di clienti; su Windows nativo non esiste sandbox, come ricorda `.claude/rules/security-permissions.md`. I risultati di un assessment descrivono le debolezze di macchine reali e sono dati riservati: non entrano in un repository tracciato, e nei documenti versionati si usano i segnaposto di `anonymization`. Uno strumento che invia a terzi ciò che rileva, come `nmap-vulners` o OSV-Scanner fuori dalla modalità offline, si dichiara come tale e si esclude dove la riservatezza lo richiede. Su una macchina aziendale vale anche il paletto 4 del progetto dedicato.

## Che cosa resta da fare

Restano da leggere alla fonte i termini d'uso di EPSS, NVD, D3FEND, del Security Compliance Toolkit, di PingCastle per uso commerciale e delle piattaforme di esercitazione, la licenza di The Sleuth Kit, e la telemetria di Nuclei e Grype, che le pagine lette non dichiarano. Le colonne «Windows nativo» marcate da verificare si controllano sull'installazione. Il primo passo pratico è il laboratorio: due macchine virtuali e Greenbone in container su questa macchina, con un primo rapporto letto in priorità con KEV ed EPSS.

## Destinazione nel catalogo

Il settore proposto è «Sicurezza informatica e assessment», riconosciuto dalla domanda se l'oggetto del progetto sia la sicurezza di sistemi che il progetto amministra o è autorizzato a verificare, e non soltanto scrivere codice sicuro, che resta nel settore dello sviluppo. Il primo pacchetto candidato è `assessment-vulnerabilita`: una guida con le scelte dei quattro livelli, un file di parametri privato per i bersagli autorizzati, gli script di allestimento del laboratorio con versioni fissate e impronte, lo script che ordina i risultati con KEV, EPSS e CVSS, e un modello di rapporto che separa ciò che lo strumento dichiara da ciò che è stato verificato a mano. Il settore si apre con quella prima voce, quando avrà superato le quattro domande di `docs/FILONI.md` con almeno una prova nel laboratorio. Se il pacchetto porterà una regola sotto `.claude/rules/`, per esempio sull'autorizzazione e sulla riservatezza dei risultati, il suo peso in caratteri si misura e si dichiara nel catalogo prima del rilascio, per la guardia dei 100.000.

[^1]: *Vulnerability assessment*, valutazione sistematica delle debolezze note di un sistema, di solito con scanner automatici, che elenca le vulnerabilità invece di provare a sfruttarle.

<!-- legami-filoni: inizio. Blocco generato da legami-filoni.py dai dati di docs/filoni.json: si corregge là, non qui. -->
## Legami

Questo filone, `cybersecurity`, sta nell'[indice dei filoni](FILONI.md) con stato *aperto*. Settore di destinazione: Sicurezza informatica e assessment.

Pacchetti: [cyber-lab](../.claude/templates/cyber-lab/README.md), [grc-skills](../.claude/templates/grc-skills/README.md). Regole: [security-permissions](../.claude/rules/security-permissions.md). Strumenti: [presidio-segreti.py](../.claude/templates/tools/presidio-segreti.py).

Altri documenti del filone: [filone-cybersecurity-censimento.md](filone-cybersecurity-censimento.md), [filone-cybersecurity-percorso.md](filone-cybersecurity-percorso.md).
<!-- legami-filoni: fine -->
