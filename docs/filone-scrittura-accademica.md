# Filone: scrittura accademica, dalla ricerca al manoscritto

Il settore Fonti, ricerca e corpus documentali copre la metà a monte del lavoro accademico, cioè trovare, leggere, verificare e citare le fonti, con `academic-researcher`, i server bibliografici, `book-bib-extract` e `latex`. La metà a valle, cioè il passaggio dal materiale raccolto a un articolo o a una tesi e la revisione critica del testo, non ha un pacchetto proprio, ma non è scoperta: la raccolta di `scientific-skills` contiene `scientific-writing`, che stende, rivede e controlla un manoscritto, `venue-templates`, che lo impagina sul modello della sede, e `peer-review`, che ne prepara una revisione strutturata, tutte con licenza MIT secondo `MAPPA-SKILL-SCIENTIFICHE.md`. Questo filone raccoglie le fonti lette il 2026-12-22 su quel tratto e dice che cosa ne discende.

## Un elenco di comandi per dottorandi, usato come lista di controllo

Circola come infografica un elenco di ventisette comandi per dottorandi, attribuito a un post su X del 2026-11-27 che non è stato letto. La pagina che lo riassume, `https://agihunt.info/en/p/1a218ba9a0e54d7dc704f4bc0a9`, ne nomina sedici e non porta repository, licenza né testo dei prompt, quindi non c'è niente da installare. Serve come lista di controllo, limitata ai sedici nomi letti; degli altri undici non si sa niente e non si afferma niente.

I sedici si ritrovano tutti in capacità esistenti. Ricerca, ricerca approfondita e rassegna stanno in `senior-researcher`, `literature-search` e `research-scoping`, con `literature-review` di `scientific-skills` come alternativa da scegliere e non da sommare. Statistica, metodo, analisi dei dati e piano dell'esperimento stanno in `statistical-analysis`, `exploratory-data-analysis`, `experimental-design` e `statistical-power` della stessa raccolta. La sintesi di un articolo sta in `deep-paper-reading`, che però resta in parte uno stub per la sua sezione di parsing e va completata prima di dirla coperta; citazioni e verifica dei fatti in `citation-tracker`, `bib-sync` e `refchecker-mcp`; l'aiuto su LaTeX in `latex`; la scaletta in `scientific-writing`; la critica in `peer-review`; i bandi in `research-grants`, che però copre i soli enti statunitensi e taiwanesi elencati nella sua descrizione; la scaletta delle diapositive in `scientific-slides`. Il solo nome che potrebbe indicare un vuoto è il piano di tesi legato a un calendario, e prima di scriverne una skill si verifica se la memoria e la roadmap del template non lo coprano già.

Ne segue la scelta: nessuna skill nuova dentro `academic-researcher`. Un progetto che scrive un articolo o una tesi prende da `scientific-skills`, con la procedura in quattro mosse del pacchetto, `scientific-writing` come fonte di riferimento per la stesura e `peer-review` come skill di revisione, leggendone prima i file, perché entrambe portano codice eseguibile. Il loro costo permanente è la sola descrizione.

## PaperOrchestra, la pipeline di Google Research

`google-research/paper-orchestra`, licenza Apache-2.0, ultimo commit letto il 2026-12-21, implementa l'articolo arXiv 2604.05018: cinque agenti, cioè scaletta, rassegna della letteratura, stesura per sezione, rifinitura e grafici, trasformano un'idea e un registro di esperimenti in un manoscritto LaTeX conforme al modello di una conferenza. Il repository `yiwen-song/paper_orchestra` è una copia personale senza licenza e non è la fonte. Tre fatti letti nel repository lo tengono fuori dal catalogo. Il programma chiama da sé soltanto modelli Gemini e OpenAI, come mostrano gli import di `utils/llm_backend_utils.py`, quindi lavora fuori dall'agente della sessione, con chiavi e spese proprie e senza la memoria del progetto. Porta i soli modelli LaTeX di CVPR 2025 e ICLR 2025, cioè nasce per articoli di apprendimento automatico, e il dataset con cui è stato valutato non è incluso. Il README avverte che non è un prodotto Google supportato.

Più vicino al modo di lavorare del template è `Ar9av/PaperOrchestra`, licenza MIT nel file del repository anche se l'API di GitHub la riporta come non riconosciuta, ultimo commit letto il 2026-12-15, creato il 2026-04-09, tre settimane prima del repository di Google. Riprende i prompt dell'appendice dell'articolo come undici skill che l'agente esegue con i propri strumenti, più script deterministici per la validazione degli schemi, il confronto approssimato dei titoli, la deduplicazione e i controlli su LaTeX. Le sue guide di integrazione trattano Claude Code, Cursor, Antigravity, Cline e Aider, non Codex. Lo script `setup.sh` non si usa: crea collegamenti nelle cartelle di account di Claude Code, Codex e Gemini, contro la regola che vuole tutto per progetto, e crea un file `.env` chiedendo chiavi, mentre il README dichiara che non ne servono; la contraddizione va chiarita prima di qualunque prova. Le chiamate al modello sono molte, fra venti e trenta per i grafici e altrettante per la rassegna secondo il suo README.

## Che cosa resta aperto

PaperOrchestra resta un'osservazione finché non si prova il porting a skill su un progetto reale, copiando a mano le skill in `.claude/skills` e in `.agents/skills` del progetto, misurando le chiamate, controllando a mano le citazioni che inserisce e verificando che funzioni anche in Codex. Se la prova riesce va confrontato con `scientific-writing`, e ne resta uno solo come fonte di riferimento per la stesura. Restano da fare il completamento di `deep-paper-reading` e la verifica del piano di tesi contro memoria e roadmap del template.

<!-- legami-filoni: inizio. Blocco generato da legami-filoni.py dai dati di docs/filoni.json: si corregge là, non qui. -->
## Legami

Questo filone, `scrittura-accademica`, sta nell'[indice dei filoni](FILONI.md) con stato *aperto*. Settore di destinazione: Fonti, ricerca e corpus documentali.

Pacchetti: [scientific-skills](../.claude/templates/scientific-skills/README.md), [academic-researcher](../.claude/templates/academic-researcher/README.md).

Filoni dello stesso settore: [proposta-motore-lettura-ancorata.md](proposta-motore-lettura-ancorata.md), [filoni-verticali.md](filoni-verticali.md).
<!-- legami-filoni: fine -->
