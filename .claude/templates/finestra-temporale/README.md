# Pacchetto opzionale: finestra-temporale

<!-- readme-summary: Scadenze per settimana e priorità confermate dal proprietario, uguali per Claude Code e Codex -->

> Le scadenze del progetto viste su una finestra di settimane, con un ordine di priorità che il proprietario conferma a ogni giro e che resta scritto. Facoltativo: lo adotta solo il progetto che lo sceglie al gate, perché non tutti i progetti vivono di scadenze.

## Il problema che risolve

Il pacchetto `alignment` tiene le scadenze nel calendario `data/scadenze.json` e le stampa a ogni avvio, in un elenco ordinato per data. Chi guida un progetto con molte date ha però bisogno di due cose che un elenco non dà. La prima è vedere le prossime settimane una per una, perché una scadenza fra tre giorni e una fra tre settimane chiedono decisioni diverse. La seconda è che l'ordine scelto con il proprietario resti scritto. Senza un registro, la conferma vive solo nella conversazione: al giro successivo l'agente ricalcola il menu da zero e il proprietario decide di nuovo le stesse cose.

Il pacchetto nasce da un progetto istanziato in cui il proprietario lavorava già così: a ogni giro le scadenze delle quattro settimane successive, settimana per settimana, un ordine proposto e confermato da lui, e poi una cosa per volta.

## Che cosa istanzia

`tools/finestra.py` va in `tools/` e la skill `skills/finestra-temporale/` va in `.claude/skills/`. Dove il progetto usa Codex, l'adattatore sotto `.agents/skills/` si genera con `python tools/sync-codex-skills.py` e non si scrive a mano. Il file `data/priorita.json` lo crea lo strumento alla prima conferma ed è versionato come il calendario. La configurazione `.claude/finestra-temporale.json` è facoltativa. Nel `CLAUDE.md` del progetto si aggiunge una riga di innesco, per esempio:

```
Finestra temporale (pacchetto finestra-temporale): a ogni giro sostanziale, prima del recap, skill `finestra-temporale` su N settimane; il recap ha il campo «Finestra» fra «In sospeso» e «Prossimo passo».
```

Il pacchetto non porta regole sempre attive, quindi non pesa sull'avvio della sessione.

## Si modula per progetto

Ogni progetto sceglie quante settimane guardare e quante cose tenere in corso, in `.claude/finestra-temporale.json`, versionato:

```
{"settimane": 6, "limite_in_corso": 3}
```

Senza il file valgono quattro settimane e cinque cose in corso. Si possono indicare anche percorsi diversi per il calendario e per le priorità, con le chiavi `scadenze` e `priorita`. Gli argomenti della riga di comando prevalgono sulla configurazione.

Le scadenze si aggiornano a ogni ripresa: la skill `riprendi` del template, dove trova `tools/finestra.py`, esegue `python tools/finestra.py --breve` prima del recap, quindi `/riprendi` in Claude Code e `$riprendi` in Codex mostrano la stessa riga. Chi vuole la riga a ogni avvio di sessione la mette anche nell'hook di apertura del pacchetto `hooks-starter`.

## Campi facoltativi del calendario

Lo strumento legge il calendario di `alignment` così com'è, e usa quattro campi in più se una voce li ha: `dipende_da`, l'elenco delle voci che devono chiudersi prima; `stima_minuti`; `esterna`, vero se la scadenza è imposta da fuori, che in assenza vale vero quando la voce ha il campo `rompe`; `richiesta_da`. Da questi nasce il punteggio della proposta: +3 se la voce sblocca altro lavoro, +3 se è esterna, +2 se si chiude entro mezz'ora, +1 se l'ha chiesta qualcun altro. Una voce con una dipendenza aperta resta fuori dalle cose in corso. Una voce non confermata entra «a rischio» quando comincia il suo preavviso. Una voce confermata e passata senza chiudersi diventa «slittata». Una conferma la cui voce è stata chiusa o tolta viene mostrata come «superata».

## Come si usa

```
python tools/finestra.py
python tools/finestra.py --settimane 6
python tools/finestra.py --breve
python tools/finestra.py --json
python tools/finestra.py --gantt
python tools/finestra.py --conferma ID-UNO,ID-DUE
python tools/finestra.py --autotest
```

La vista mette in testa le voci scadute e poi una sezione per settimana, dal lunedì alla domenica, a partire da quella corrente. Le voci con il campo `chiusa` non compaiono. Accanto alle voci confermate c'è la loro posizione, e in fondo c'è l'elenco delle voci della finestra ancora da decidere. Una conferma uguale a quella registrata non riscrive il file, nemmeno la data. Un identificativo sconosciuto, ripetuto o chiuso fa uscire lo strumento con 2, senza scrivere niente.

## Rapporto con gli altri pacchetti

È complementare ad `alignment`, di cui legge il calendario senza cambiarne il formato: quello dice che una data si avvicina, questo aiuta a decidere in che ordine affrontarle. È diverso da `roadmap`, che ordina il lavoro per costo e prende le voci da un proprio file dati: un progetto può usarli tutti e due.

Prima di costruirlo si sono guardate quattro skill open source di pianificazione per Claude Code e Codex, e da ciascuna si è preso un pezzo, riscritto e non copiato. Da `weekly-plan` di seabbs (MIT) vengono il punteggio di priorità e i tre gruppi della proposta. Da `ctx-planning` (MIT) vengono il limite delle cose in corso, il riporto di ciò che slitta e lo spareggio. Da `timeline-planning` di britt (MIT) vengono le dipendenze fra voci e il diagramma Mermaid, insieme alla cautela di non mettere i due punti nelle etichette. Da `milestone-management` di troykelly, che non dichiara una licenza e da cui quindi si è preso solo l'idea, viene lo stato «a rischio» con l'annotazione dello slittamento. Il confronto, con le fonti, sta nel documento del filone `docs/filone-gestione-progetti.md`.

## Quando non offrirlo

Non si offre a un progetto senza `data/scadenze.json`, né a uno le cui scadenze stanno in poche righe che si leggono a colpo d'occhio. Un progetto che lo adotta e poi smette di usarlo lo dichiara rimandato in `.claude/pacchetti.json`, e il recap torna senza il campo «Finestra».
