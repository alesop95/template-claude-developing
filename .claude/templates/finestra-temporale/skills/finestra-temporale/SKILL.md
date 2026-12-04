---
name: finestra-temporale
description: >
  Mostra le scadenze del progetto su una finestra di settimane scelta dal progetto, dalla
  settimana corrente in avanti e con le voci scadute in testa, propone un ordine di priorità con
  un punteggio e registra quello che il proprietario conferma. Usare a fine di ogni giro di lavoro
  sostanziale nei progetti che hanno adottato il pacchetto finestra-temporale, alla ripresa con
  riprendi, quando si chiede che cosa è urgente o che cosa fare adesso, e quando il proprietario
  conferma o cambia un ordine di priorità.
---

## Finestra allo stato corrente

!`python tools/finestra.py`

## Che cosa fare

Lo stato sta in tre file del progetto: il calendario `data/scadenze.json`, le priorità confermate `data/priorita.json` e la configurazione `.claude/finestra-temporale.json`, che fissa quante settimane guardare e quante cose tenere in corso. Lo strumento è l'unico che li legge e che scrive le conferme, quindi Claude Code e Codex vedono la stessa cosa e rilanciarlo non cambia niente.

1. Eseguire `python tools/finestra.py --json`. Non passare `--settimane` se il proprietario non lo chiede: il numero lo decide la configurazione del progetto.
2. Mostrare le voci scadute e una sezione per settimana, con data, identificativo, etichetta e, se ci sono, priorità confermata, stato (slittata, a rischio) e dipendenze aperte. In testa vanno le conferme superate, cioè voci confermate poi chiuse o tolte dal calendario, e le voci slittate, cioè confermate e passate senza essere chiuse.
3. Proporre l'ordine partendo dal campo `proposta`: prima le confermate ancora aperte, poi le altre per punteggio. Il punteggio vale +3 se la voce sblocca altro lavoro, +3 se la scadenza è imposta da fuori, +2 se si chiude in mezz'ora, +1 se l'ha chiesta qualcun altro; a parità contano la data e l'identificativo. Il punteggio è un suggerimento e non sostituisce il giudizio: ogni posizione porta una ragione di una riga, cioè che cosa si rompe se slitta, quanto costa chiuderla e da che cosa dipende. Le voci si dividono in «da fare», «da fare se c'è tempo» e «può aspettare», e «da fare» non supera il limite delle cose in corso (`in_corso`). Una voce bloccata da una dipendenza aperta non va in «da fare»: in quella posizione va la dipendenza.
4. Chiedere la conferma. Il proprietario può confermare, cambiare l'ordine o rimandare una voce.
5. Registrare solo l'ordine confermato, con `python tools/finestra.py --conferma ID1,ID2,...`. Non registrare mai un ordine che il proprietario non ha confermato. Lo strumento conserva le conferme precedenti nello `storico` e non scrive niente se l'ordine è identico a quello registrato.
6. Nel recap di fine giro, il campo «Finestra» riporta la riga di `--breve` e, settimana per settimana, le voci con le priorità confermate.

Alla ripresa con `riprendi`, nel recap entra la sola riga di `--breve`; la vista completa e la conferma si fanno qui. Per vedere la finestra come diagramma si usa `--gantt`, che produce un diagramma Mermaid da incollare in un documento. Una voce si chiude nel calendario con il campo `chiusa` (data), non nelle priorità. Se lo strumento esce con 2, il messaggio dice quale file, campo o identificativo non va: si corregge la causa e non si aggira lo strumento.
