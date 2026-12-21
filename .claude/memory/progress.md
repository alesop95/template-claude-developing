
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
