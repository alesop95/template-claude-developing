---
name: vault
description: >
  La memoria del progetto letta come un secondo cervello, per collegamenti invece che per
  cartelle. Si carica quando serve sapere perché o quando una cosa è stata decisa, che cosa
  dipende da un documento, dove una questione è già stata trattata, o prima di scrivere su un
  tema che il progetto potrebbe aver già deciso. Usa vault-progetto.py trova e vicini, che non
  chiedono Obsidian aperto.
---

# Il vault come secondo cervello

La memoria versionata del progetto, cioè la memoria di lavoro, le schede di contesto, la documentazione, le skill, le regole e i pacchetti, è già un grafo: i documenti si citano fra loro. Questa skill la fa leggere così. Il vault Obsidian, la cartella `_vault-<nome del progetto>` creata dal pacchetto `vault-di-progetto`, mostra lo stesso grafo a chi legge a video. I due comandi qui sotto leggono invece le cartelle vere, quindi funzionano anche dove il vault non è mai stato creato e su qualunque macchina, per Claude Code e per Codex.

## Leggere

Si parte dal token, come chiede `.claude/rules/recupero-dei-fatti.md`, e si allarga per collegamenti:

```
python .claude/templates/vault-di-progetto/tools/vault-progetto.py trova <parole> [--limite 15]
python .claude/templates/vault-di-progetto/tools/vault-progetto.py vicini <file o nome della nota>
```

`trova` ordina le note per pertinenza e mostra la riga che combacia. `vicini` elenca ciò che la nota cita e ciò che la cita. Si leggono solo i vicini pertinenti alla domanda, non tutti. Dopo una decisione trovata così, si cercano anche le note che la citano: una decisione emendata più tardi sta quasi sempre in una nota in entrata.

Il comando non sostituisce la ricerca del token sull'intero repository, che resta il primo passo. Serve dopo, a ricostruire il contesto di ciò che la ricerca ha trovato, ed è il modo in cui una decisione presa mesi prima torna in sessione invece di essere ridecisa.

## Scrivere

Il grafo è utile quanto i collegamenti che contiene. Nella voce di work-log, nella ADR e nella scheda toccate dal giro, il rimando a un altro file del progetto si scrive come collegamento Markdown relativo, non fra apici inversi: un nome fra apici inversi non è un arco. I wikilink di Obsidian restano per le note che vivono solo nel vault, perché GitHub non li mostra.

## Il vault per chi legge

Dove il pacchetto `vault-di-progetto` è adottato, `python .claude/templates/vault-di-progetto/tools/vault-progetto.py crea --ignora` crea la cartella del vault e `aggiorna` la tiene allineata. Una vecchia cartella `_vault` continua a funzionare; per passare al nome nuovo si aggiunge `_vault-<nome del progetto>/` al `.gitignore`, si chiude Obsidian, si rinomina la cartella a mano e si lancia `aggiorna`, così la configurazione di Obsidian resta; poi in Obsidian si apre la cartella nuova. La cartella è una vista ignorata da git: ciò che si scrive in Obsidian finisce nei file veri.
