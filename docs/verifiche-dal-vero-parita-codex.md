# Verifiche dal vero della parità con Codex

Le prove automatiche della matrice `.claude/templates/parita-client.json` esercitano ponte, generatore, installatori e passata senza un client acceso. Le caselle seguenti si possono spuntare solo con Codex aperto, perché Codex esegue un hook nuovo dopo che una persona lo ha approvato con `/hooks`, e una sessione dell'agente non può approvarlo da sé. Il principio sta nella sezione 25 di `.claude/PROJECT-SYSTEM.md`. Ogni casella dice che cosa si deve vedere; finché non è spuntata la funzionalità è scritta e provata a banco, non verificata sul client.

- [ ] Dopo `Installa-Codex.ps1` su una radice, la prima sessione mostra «Hooks need review» con l'hook SessionEnd del wipe; approvato, `hooks\codex-fine-sessione.log` della radice registra «pulizia programmata» alla chiusura e, pochi secondi dopo, «pulizia conclusa». In `/hooks` non deve comparire l'avviso «clamping SessionEnd hook timeout to 3s»: il 2026-12-01, con Codex 0.172, compariva, e nessuna radice aveva il registro, quindi l'hook non aveva scritto niente.
- [ ] Una sessione avviata con `$env:CODEX_HOME` impostato e `codex` nudo, senza wrapper, alla chiusura sparisce da `codex resume` e il suo scratchpad sotto `Temp\codex` non c'è più.
- [ ] Una sessione avviata con `codex-account<N>` non programma una seconda pulizia: il registro dell'hook non ha una riga nuova, e la pulizia la fa il wrapper.
- [ ] Aperta una sessione Codex in un progetto allineato, l'avvio mostra la richiesta di fiducia per `.codex/hooks.json`; approvato, il primo messaggio dell'agente riporta l'uscita degli hook di apertura del progetto e la riga dello scratchpad.
- [ ] Nella stessa sessione, dopo `/clear` o una compattazione, l'agente riceve la testa di `_notes/RESUME-PROMPT.md`, come in Claude Code.
- [ ] In un progetto con `Read(.env)` fra i divieti, la richiesta di leggere `.env` mostra «Blocked by hook» con il motivo, e `git status` passa.
- [ ] Un subagent di progetto compare fra i ruoli di Codex con il nome del file di `.claude/agents` e, avviato, legge il file canonico prima di cominciare. <!-- ref-assente -->
- [ ] `python .claude/templates/tools/pulisci-scratchpad.py <percorso nello scratchpad>` parte in Codex senza chiedere approvazione, per la regola di `rules\template.rules`.
