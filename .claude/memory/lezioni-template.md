# Lezioni per il template

> Le lezioni nate in questo progetto che valgono oltre il progetto, cioè che passano le due domande della sezione 16 di `.claude/PROJECT-SYSTEM.md`: restano vere tolti i nomi propri, e non sono già nella testa di chi lavora bene. Una voce per lezione, creata con `python .claude/templates/tools/lezioni-template.py nuova` nel giro di lavoro in cui la lezione nasce. Lo stato non si scrive qui: una lezione è recepita quando il template la elenca in `.claude/templates/lezioni-recepite.json`, che arriva con l'allineamento.

Adottato il: 2026-12-23

## L-001 - 2026-12-23 - Una funzione che accumula casi limite a ogni revisione si toglie

Sei revisioni di seguito sulla rinomina automatica del vault hanno trovato ogni volta casi nuovi (permessi git da WSL, metacaratteri di gitignore, esclusioni globali, cartelle vuote, rinomine rifiutate), tutti con lo stesso rischio: un vault non ignorato che entra in un commit pubblico. Quando una funzione automatica produce rilievi nuovi a ogni giro e il suo danno possibile è irreversibile, si toglie e si sostituisce con un avviso e i comandi manuali già provati, invece di aggiungere la difesa successiva.

## L-002 - 2026-12-23 - update-index --chmod su un file modificato ne porta anche il contenuto

git update-index --chmod=+x <file> riscrive la voce dell'indice dal file su disco: se il file ha modifiche non committate, il commit che segue le porta con il bit. Il bit si cambia solo su file senza modifiche, oppure con git add --chmod=+x quando le modifiche vanno incluse di proposito. Nello stesso passo due righe di comando oltre i cento caratteri, incollate nel terminale, si sono spezzate e hanno applicato il bit a 3 file su 8: la regola sulla lunghezza delle righe vale anche per i comandi di una consegna manuale.

## L-003 - 2026-12-23 - Un codice di uscita zero non dice che il comando giusto è partito

In chiudi-sessione.ps1 una variabile che teneva il percorso di PowerShell è stata riassegnata a un file .py; il lancio successivo apriva quel file con il programma associato e usciva con 0, e il passo del wipe si dichiarava ok senza essere mai partito. Un passo che delega a un altro processo verifica che sia partito l'eseguibile atteso, o almeno un suo effetto, non solo il codice di uscita; e una variabile che porta un eseguibile non si riusa per altro.
