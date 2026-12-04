# Pacchetto finestra-temporale - piano di realizzazione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** pacchetto facoltativo che mostra le scadenze di `data/scadenze.json` per settimane e registra le priorità confermate dal proprietario, uguale per Claude Code e Codex.

**Architecture:** uno strumento Python deterministico senza dipendenze, che è l'unico a leggere e scrivere lo stato, e una skill che lo usa a fine giro. Lo stato vive in due file del progetto.

**Tech Stack:** Python 3 (sola libreria standard), Markdown.

**Spec:** `docs/filone-gestione-progetti.md`

## Global Constraints

- Nessuna dipendenza oltre la libreria standard.
- Il calendario si legge con `utf-8-sig`; `priorita.json` si scrive in UTF-8 senza BOM, con fine riga LF.
- Una voce è chiusa se ha il campo `chiusa` non vuoto, e allora è esclusa.
- L'etichetta di una voce è il campo `breve`, e in sua assenza `cosa`.
- Le settimane vanno dal lunedì alla domenica e partono dalla settimana di `--oggi`, che per impostazione predefinita è la data di sistema. Il numero predefinito è 4.
- Codici di uscita: 0 riuscito, 2 errore di ingresso (file assente, JSON non valido, identificativo sconosciuto), senza nessuna scrittura.
- Niente nomi di progetto, persone o valori reali nei file del pacchetto.

## Review Focus

- Calendario senza la chiave `scadenze`, o con una voce senza `data` o con una data malformata: la voce si salta e viene contata in una riga «voci ignorate», senza fermare lo strumento.
- `--conferma` con un identificativo duplicato: errore 2, senza scrivere.
- `--conferma` con una voce chiusa: errore 2, perché confermare una cosa chiusa è un errore.
- `priorita.json` assente: la vista dice «nessuna conferma registrata».
- `priorita.json` illeggibile: errore 2, senza sovrascriverlo.

---

### Task 1: lo strumento `finestra.py` con l'autotest

**Files:**
- Create: `.claude/templates/finestra-temporale/tools/finestra.py`

**Interfaces:**
- Produces: CLI `python tools/finestra.py [--scadenze data/scadenze.json] [--priorita data/priorita.json] [--settimane 4] [--oggi AAAA-MM-GG] [--conferma ID1,ID2,...] [--json] [--autotest]`. Formato di `priorita.json`: `{"versione": 1, "confermata_il": "<ISO con fuso>", "ordine": ["ID", ...]}`. Con `--json` stampa `{"oggi", "scadute": [...], "settimane": [{"dal", "al", "voci": [...]}], "confermate": [...], "da_decidere": [...], "ignorate": N}`, dove ogni voce è `{"id", "data", "etichetta", "priorita": N o null}`.

- [ ] **Step 1: scrivere l'autotest**, attivato da `--autotest`, che costruisce un calendario in una cartella temporanea e verifica che:
  - con `oggi=2026-12-04` una voce del 2026-12-01 finisca fra le scadute e una del 2026-12-07 nella seconda settimana, quella dal 07/12 al 13/12;
  - una voce con `chiusa` non compaia da nessuna parte;
  - una voce con data malformata venga contata fra le ignorate;
  - `--conferma A,B` scriva `ordine == ["A","B"]` e che un secondo `--conferma A,B` lasci il file identico byte per byte;
  - `--conferma` con un identificativo sconosciuto, duplicato o chiuso esca con 2 e lasci il file com'era;
  - una voce della finestra non confermata compaia in `da_decidere`.
- [ ] **Step 2: eseguirlo e verificare che fallisca.** `python finestra.py --autotest` deve fallire, perché lo strumento ancora non esiste.
- [ ] **Step 3: implementare** `carica_calendario(percorso) -> (voci_aperte, ignorate)`, `vista(voci, conferme, oggi, settimane) -> dict`, `conferma(percorso, ids, voci_aperte) -> bool`, che restituisce False se il file è rimasto invariato, e `stampa(vista)`. Prima di confrontare, la scrittura serializza il contenuto e non tocca il file se l'ordine coincide con quello registrato.
- [ ] **Step 4: verificare.** `python finestra.py --autotest` deve chiudere con «autotest: N/N superati» e uscire con 0.

### Task 2: la skill, il README del pacchetto e la voce di catalogo

**Files:**
- Create: `.claude/templates/finestra-temporale/skills/finestra-temporale/SKILL.md`
- Create: `.claude/templates/finestra-temporale/README.md`
- Modify: `.claude/templates/PACKAGES.md`, aggiungendo nel settore «Fondamenta e igiene del progetto», dopo `roadmap`, una riga con le cinque colonne.
- Modify: `docs/FILONI.md`, aggiungendo una riga all'indice con il tema «Gestione dei progetti», chiusa come voce di catalogo.

**Interfaces:**
- Consumes: la CLI del Task 1.

- [ ] **Step 1: scrivere la SKILL.md.** Il frontmatter porta `name: finestra-temporale` e una descrizione con i trigger: fine di un giro sostanziale in un progetto che l'ha adottata, la domanda «che cosa è urgente», la conferma di un ordine di priorità. Il corpo segue questi passi: eseguire lo strumento con `--json`; mostrare le voci scadute e le settimane; proporre un ordine con una ragione per posizione; chiedere la conferma; registrarla con `--conferma`; non registrare mai un ordine che il proprietario non ha confermato.
- [ ] **Step 2: scrivere il README.** Contiene il problema, il rapporto con `alignment` e con `roadmap`, che cosa installa (`tools/finestra.py`, la skill, il modello di `priorita.json`), la riga da aggiungere al `CLAUDE.md` del progetto per il campo «Finestra», la parità con Codex tramite `sync-codex-skills.py` e il comando di autotest.
- [ ] **Step 3: verificare.** Eseguire `python tools/md-unwrap.py --check` sui file nuovi e `python tools/fix-dashes.py` in modalità di controllo, senza nessun riscontro.

### Task 3: adozione nel progetto che l'ha chiesto

Questo task si svolge nel progetto istanziato, non nel template.

- [ ] Copiare lo strumento e la skill, generare l'adattatore Codex e registrare in `.claude/pacchetti.json` `finestra-temporale` come adottato.
- [ ] Sostituire la preferenza locale con un rimando alla skill.
- [ ] Eseguire lo strumento sul calendario reale e confrontarne a campione l'uscita con il calendario.
