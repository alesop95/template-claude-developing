#!/usr/bin/env python3
"""Finestra temporale delle scadenze e priorità confermate.

Legge il calendario `data/scadenze.json` (formato del pacchetto alignment), salta le voci
chiuse, e mostra le voci scadute e le prossime settimane, dal lunedì alla domenica, con un
ordine proposto e le priorità confermate dal proprietario in `data/priorita.json`.
Si modula per progetto con `.claude/finestra-temporale.json` (settimane, limite delle cose
in corso, percorsi); gli argomenti della riga di comando prevalgono.
Rilanciare non cambia niente: una conferma identica non riscrive il file.
Solo libreria standard. Uscita 0 riuscito, 2 errore di ingresso, senza scrivere niente.

    python tools/finestra.py                 vista completa
    python tools/finestra.py --breve         una riga, per /riprendi e per gli hook
    python tools/finestra.py --json          per l'agente
    python tools/finestra.py --gantt         diagramma Mermaid della finestra
    python tools/finestra.py --conferma ID-UNO,ID-DUE
    python tools/finestra.py --autotest

Campi facoltativi di una voce del calendario, letti se ci sono: `dipende_da` (elenco di id),
`stima_minuti`, `esterna` (vero se la scadenza è imposta da fuori; in assenza vale la presenza
di `rompe`), `richiesta_da`. Il punteggio di proposta e i criteri di spareggio riprendono le
skill open source elencate nel filone `docs/filone-gestione-progetti.md` del template.
"""
import argparse
import datetime as dt
import json
import os
import sys
import tempfile

CONFIG_PREDEFINITA = {'settimane': 4, 'limite_in_corso': 5,
                      'scadenze': 'data/scadenze.json', 'priorita': 'data/priorita.json'}
STORICO_MAX = 20


class ErroreIngresso(Exception):
    pass


def _data(testo):
    try:
        return dt.date.fromisoformat(str(testo)[:10])
    except (TypeError, ValueError):
        return None


def carica_config(percorso):
    """Configurazione del progetto sopra i valori predefiniti; file assente vale i predefiniti."""
    c = dict(CONFIG_PREDEFINITA)
    if not percorso or not os.path.exists(percorso):
        return c
    try:
        with open(percorso, encoding='utf-8-sig') as f:
            dati = json.load(f)
    except json.JSONDecodeError as e:
        raise ErroreIngresso('configurazione non leggibile: %s (%s)' % (percorso, e))
    if not isinstance(dati, dict):
        raise ErroreIngresso('configurazione non e un oggetto: %s' % percorso)
    c.update({k: v for k, v in dati.items() if k in CONFIG_PREDEFINITA})
    return c


def carica_calendario(percorso):
    """Restituisce (voci, numero di voci ignorate perché senza id o data valida)."""
    try:
        with open(percorso, encoding='utf-8-sig') as f:
            dati = json.load(f)
    except FileNotFoundError:
        raise ErroreIngresso('calendario assente: %s' % percorso)
    except json.JSONDecodeError as e:
        raise ErroreIngresso('calendario non leggibile: %s (%s)' % (percorso, e))
    voci, ignorate = [], 0
    for v in dati.get('scadenze', []) if isinstance(dati, dict) else []:
        giorno = _data(v.get('data')) if isinstance(v, dict) else None
        if giorno is None or not v.get('id'):
            ignorate += 1
            continue
        dip = v.get('dipende_da') or []
        try:
            preavviso = int(v.get('preavviso_giorni') or 0)
        except (TypeError, ValueError):
            preavviso = 0
        voci.append({'id': v['id'], 'data': giorno, 'etichetta': v.get('breve') or v.get('cosa') or '',
                     'chiusa': bool(v.get('chiusa')), 'preavviso': preavviso,
                     'dipende_da': [dip] if isinstance(dip, str) else list(dip),
                     'stima_minuti': v.get('stima_minuti'), 'richiesta_da': v.get('richiesta_da'),
                     'esterna': bool(v.get('esterna', bool(v.get('rompe'))))})
    voci.sort(key=lambda x: (x['data'], x['id']))
    return voci, ignorate


def carica_conferme(percorso):
    """Restituisce il dizionario di priorita.json, o None se il file non esiste."""
    try:
        with open(percorso, encoding='utf-8-sig') as f:
            c = json.load(f)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError as e:
        raise ErroreIngresso('priorita non leggibili: %s (%s)' % (percorso, e))
    if not isinstance(c, dict) or not isinstance(c.get('ordine'), list):
        raise ErroreIngresso('priorita senza elenco ordine: %s' % percorso)
    return c


def punteggio(voce, aperte):
    """Sblocca altro lavoro +3, scadenza esterna +3, chiusura entro 30 minuti +2, chiesta da altri +1."""
    p = 0
    if any(voce['id'] in x['dipende_da'] for x in aperte if x['id'] != voce['id']):
        p += 3
    if voce['esterna']:
        p += 3
    if isinstance(voce['stima_minuti'], (int, float)) and voce['stima_minuti'] <= 30:
        p += 2
    if voce['richiesta_da']:
        p += 1
    return p


def vista(voci, conferme, oggi, settimane, ignorate=0, limite_in_corso=5):
    if settimane < 1:
        raise ErroreIngresso('le settimane devono essere almeno 1')
    ordine = (conferme or {}).get('ordine', [])
    pos = {i: n + 1 for n, i in enumerate(ordine)}
    aperte = [x for x in voci if not x['chiusa']]
    ids_aperte = {x['id'] for x in aperte}
    inizio = oggi - dt.timedelta(days=oggi.weekday())
    fine = inizio + dt.timedelta(days=7 * settimane - 1)

    def voce(x):
        bloccata = [d for d in x['dipende_da'] if d in ids_aperte]
        if x['data'] < oggi:
            stato = 'slittata' if x['id'] in pos else 'scaduta'
        elif x['data'] - dt.timedelta(days=x['preavviso']) <= oggi and x['id'] not in pos:
            stato = 'a rischio'
        else:
            stato = 'in finestra'
        return {'id': x['id'], 'data': x['data'].isoformat(), 'etichetta': x['etichetta'],
                'priorita': pos.get(x['id']), 'punteggio': punteggio(x, aperte),
                'bloccata_da': bloccata, 'stato': stato}

    scadute = [voce(x) for x in aperte if x['data'] < oggi]
    blocchi = []
    for n in range(settimane):
        dal = inizio + dt.timedelta(days=7 * n)
        al = dal + dt.timedelta(days=6)
        blocchi.append({'dal': dal.isoformat(), 'al': al.isoformat(),
                        'voci': [voce(x) for x in aperte if max(dal, oggi) <= x['data'] <= al]})
    nella = scadute + [x for b in blocchi for x in b['voci']]
    per_id = {x['id']: x for x in nella}
    confermate_aperte = [i for i in ordine if i in per_id]
    da_decidere = sorted((x for x in nella if x['id'] not in pos),
                         key=lambda x: (-x['punteggio'], x['data'], x['id']))
    proposta = confermate_aperte + [x['id'] for x in da_decidere]
    in_corso = [i for i in proposta if not per_id[i]['bloccata_da']][:limite_in_corso]
    return {'oggi': oggi.isoformat(), 'fine_finestra': fine.isoformat(), 'settimane_n': settimane,
            'scadute': scadute, 'settimane': blocchi,
            'confermate': ordine, 'confermata_il': (conferme or {}).get('confermata_il'),
            'superate': [i for i in ordine if i not in ids_aperte],
            'slittate': [x['id'] for x in scadute if x['stato'] == 'slittata'],
            'a_rischio': [x['id'] for x in nella if x['stato'] == 'a rischio'],
            'da_decidere': [x['id'] for x in da_decidere],
            'proposta': proposta, 'in_corso': in_corso, 'limite_in_corso': limite_in_corso,
            'ignorate': ignorate}


def conferma(percorso, ids, voci):
    """Registra l'ordine. True se il file è stato scritto, False se era già identico."""
    aperte = {x['id'] for x in voci if not x['chiusa']}
    chiuse = {x['id'] for x in voci if x['chiusa']}
    if not ids:
        raise ErroreIngresso('conferma vuota')
    if len(set(ids)) != len(ids):
        raise ErroreIngresso('identificativo ripetuto nella conferma')
    for i in ids:
        if i in chiuse:
            raise ErroreIngresso('voce chiusa, non si conferma: %s' % i)
        if i not in aperte:
            raise ErroreIngresso('identificativo sconosciuto: %s' % i)
    prima = carica_conferme(percorso)
    if prima is not None and prima.get('ordine') == list(ids):
        return False
    storico = list((prima or {}).get('storico', []))
    if prima is not None:
        storico.insert(0, {'confermata_il': prima.get('confermata_il'), 'ordine': prima.get('ordine')})
    adesso = dt.datetime.now().astimezone().isoformat(timespec='seconds')
    testo = json.dumps({'versione': 1, 'confermata_il': adesso, 'ordine': list(ids),
                        'storico': storico[:STORICO_MAX]}, ensure_ascii=False, indent=2) + '\n'
    cartella = os.path.dirname(os.path.abspath(percorso))
    os.makedirs(cartella, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=cartella, suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as f:
            f.write(testo)
        os.replace(tmp, percorso)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise
    return True


def breve(v):
    n_sett = sum(len(b['voci']) for b in v['settimane'])
    conf = ('conferma del %s' % v['confermata_il'][:10]) if v['confermata_il'] else 'nessuna conferma'
    pezzi = ['Finestra %d settimane al %s: %d scadute, %d in finestra, %d da decidere, %s' % (
        v['settimane_n'], v['fine_finestra'], len(v['scadute']), n_sett, len(v['da_decidere']), conf)]
    if v['slittate']:
        pezzi.append('slittate: ' + ', '.join(v['slittate']))
    if v['superate']:
        pezzi.append('conferme superate: ' + ', '.join(v['superate']))
    return '; '.join(pezzi)


def _riga(x):
    p = ('P%-2d ' % x['priorita']) if x['priorita'] else '    '
    giorno = dt.date.fromisoformat(x['data']).strftime('%d/%m')
    extra = []
    if x['stato'] in ('slittata', 'a rischio'):
        extra.append(x['stato'])
    if x['bloccata_da']:
        extra.append('bloccata da ' + ', '.join(x['bloccata_da']))
    if x['punteggio']:
        extra.append('punti %d' % x['punteggio'])
    coda = ('  [' + '; '.join(extra) + ']') if extra else ''
    return '  %s%s  %s  %s%s' % (p, giorno, x['id'], x['etichetta'], coda)


def stampa(v):
    out = ['FINESTRA TEMPORALE al %s, %d settimane fino al %s' % (
        dt.date.fromisoformat(v['oggi']).strftime('%d/%m/%Y'), v['settimane_n'],
        dt.date.fromisoformat(v['fine_finestra']).strftime('%d/%m/%Y'))]
    if v['confermata_il']:
        out.append('Priorita confermate il %s: %s' % (v['confermata_il'], ', '.join(v['confermate']) or 'nessuna'))
    else:
        out.append('Nessuna conferma di priorita registrata')
    if v['superate']:
        out.append('Conferme superate, voci chiuse o tolte dal calendario: ' + ', '.join(v['superate']))
    out.append('')
    out.append('SCADUTE (%d)' % len(v['scadute']))
    out += [_riga(x) for x in v['scadute']] or ['  nessuna']
    for b in v['settimane']:
        dal, al = dt.date.fromisoformat(b['dal']), dt.date.fromisoformat(b['al'])
        out.append('')
        out.append('SETTIMANA %s - %s (%d)' % (dal.strftime('%d/%m'), al.strftime('%d/%m'), len(b['voci'])))
        out += [_riga(x) for x in b['voci']] or ['  nessuna']
    out.append('')
    out.append('IN CORSO, al massimo %d: %s' % (v['limite_in_corso'], ', '.join(v['in_corso']) or 'nessuna'))
    out.append('DA DECIDERE (%d), per punteggio: %s' % (len(v['da_decidere']), ', '.join(v['da_decidere']) or 'nessuna'))
    if v['ignorate']:
        out.append('Voci ignorate perche senza id o data valida: %d' % v['ignorate'])
    print('\n'.join(out))


def gantt(v):
    """Diagramma Mermaid della finestra: una pietra miliare per voce, le scadute in evidenza."""
    def pulito(t):
        return ''.join(c for c in t if c not in ':#;')[:60].strip() or 'voce'
    righe = ['gantt', '    title Finestra al %s' % v['oggi'], '    dateFormat YYYY-MM-DD']
    sezioni = [('Scadute', v['scadute'])] + [('Settimana dal %s' % b['dal'], b['voci']) for b in v['settimane']]
    n = 0
    for titolo, voci in sezioni:
        if not voci:
            continue
        righe.append('    section %s' % titolo)
        for x in voci:
            n += 1
            stato = 'crit, ' if x['stato'] in ('scaduta', 'slittata') else ''
            righe.append('    %s %s :%smilestone, v%d, %s, 0d' % (pulito(x['id']), pulito(x['etichetta']), stato, n, x['data']))
    return '\n'.join(righe)


def autotest():
    esiti = []

    def prova(nome, cond):
        esiti.append((nome, bool(cond)))

    def rifiuta(nome, funzione):
        try:
            funzione()
            prova(nome, False)
        except ErroreIngresso:
            prova(nome, True)

    with tempfile.TemporaryDirectory() as d:
        cal = os.path.join(d, 'scadenze.json')
        pri = os.path.join(d, 'priorita.json')
        dati = {'scadenze': [
            {'id': 'SCADUTA', 'data': '2026-12-01', 'breve': 'gia passata'},
            {'id': 'SECONDA', 'data': '2026-12-07', 'cosa': 'seconda settimana', 'dipende_da': ['OGGI']},
            {'id': 'CHIUSA', 'data': '2026-12-05', 'breve': 'chiusa', 'chiusa': '2026-12-02'},
            {'id': 'MALE', 'data': '2026-13-40', 'breve': 'data sbagliata'},
            {'id': 'OGGI', 'data': '2026-12-04', 'breve': 'oggi'},
            {'id': 'ESTERNA', 'data': '2026-12-20', 'breve': 'rinnovo: carta', 'rompe': 'si ferma il servizio',
             'stima_minuti': 15, 'preavviso_giorni': 30},
            {'id': 'LONTANA', 'data': '2027-03-01', 'breve': 'fuori finestra'},
        ]}
        with open(cal, 'w', encoding='utf-8-sig') as f:
            json.dump(dati, f)
        voci, ignorate = carica_calendario(cal)
        oggi = dt.date(2026, 12, 4)
        v = vista(voci, None, oggi, 4, ignorate)

        def trova(vv, i):
            return [x for x in vv['scadute'] + [y for b in vv['settimane'] for y in b['voci']] if x['id'] == i][0]
        prova('scaduta fra le scadute', [x['id'] for x in v['scadute']] == ['SCADUTA'])
        prova('seconda settimana dal 07/12', v['settimane'][1]['dal'] == '2026-12-07' and [x['id'] for x in v['settimane'][1]['voci']] == ['SECONDA'])
        prova('etichetta da cosa', trova(v, 'SECONDA')['etichetta'] == 'seconda settimana')
        tutte = [x['id'] for x in v['scadute']] + [x['id'] for s in v['settimane'] for x in s['voci']]
        prova('chiusa esclusa', 'CHIUSA' not in tutte)
        prova('fuori finestra esclusa', 'LONTANA' not in tutte)
        prova('data malformata ignorata e contata', ignorate == 1 and v['ignorate'] == 1)
        prova('quattro settimane dal lunedi', len(v['settimane']) == 4 and v['settimane'][0]['dal'] == '2026-11-30')
        prova('punteggio esterna e rapida', trova(v, 'ESTERNA')['punteggio'] == 5)
        prova('punteggio di chi sblocca', trova(v, 'OGGI')['punteggio'] == 3)
        prova('dipendenza aperta blocca', trova(v, 'SECONDA')['bloccata_da'] == ['OGGI'])
        prova('a rischio nel preavviso', 'ESTERNA' in v['a_rischio'])
        prova('da decidere per punteggio', v['da_decidere'] == ['ESTERNA', 'OGGI', 'SCADUTA', 'SECONDA'])
        prova('bloccata non in corso', 'SECONDA' not in v['in_corso'])
        prova('limite in corso', len(vista(voci, None, oggi, 4, 0, 2)['in_corso']) == 2)
        rifiuta('settimane zero rifiutate', lambda: vista(voci, None, oggi, 0))
        prova('prima conferma scrive', conferma(pri, ['OGGI', 'SCADUTA'], voci) is True)
        primo = open(pri, 'rb').read()
        prova('seconda conferma identica non scrive', conferma(pri, ['OGGI', 'SCADUTA'], voci) is False and open(pri, 'rb').read() == primo)
        prova('ordine registrato', json.loads(primo.decode('utf-8'))['ordine'] == ['OGGI', 'SCADUTA'])
        for nome, ids in (('sconosciuto', ['NESSUNO']), ('duplicato', ['OGGI', 'OGGI']), ('chiusa', ['CHIUSA']), ('vuota', [])):
            rifiuta('conferma rifiuta ' + nome, lambda ids=ids: conferma(pri, ids, voci))
            prova('file intatto dopo ' + nome, open(pri, 'rb').read() == primo)
        c = carica_conferme(pri)
        v2 = vista(voci, c, oggi, 4)
        prova('priorita segnata', [x['priorita'] for x in v2['scadute']] == [2])
        prova('confermata scaduta e slittata', v2['slittate'] == ['SCADUTA'])
        prova('proposta parte dalle confermate', v2['proposta'][:2] == ['OGGI', 'SCADUTA'])
        prova('da decidere dopo la conferma', v2['da_decidere'] == ['ESTERNA', 'SECONDA'])
        conferma(pri, ['ESTERNA'], voci)
        c3 = carica_conferme(pri)
        prova('storico conserva la conferma precedente', c3['storico'][0]['ordine'] == ['OGGI', 'SCADUTA'])
        voci_chiusa = [dict(x, chiusa=True) if x['id'] == 'ESTERNA' else x for x in voci]
        prova('conferma superata se la voce si chiude', vista(voci_chiusa, c3, oggi, 4)['superate'] == ['ESTERNA'])
        prova('riga breve', breve(v2).startswith('Finestra 4 settimane al 2026-12-27: 1 scadute'))
        g = gantt(v2)
        prova('gantt valido e senza due punti nelle etichette', g.startswith('gantt') and 'milestone' in g and 'rinnovo carta' in g)
        prova('conferme assenti', carica_conferme(os.path.join(d, 'assente.json')) is None)
        rotto = os.path.join(d, 'rotto.json')
        with open(rotto, 'w') as f:
            f.write('{non json')
        rifiuta('priorita illeggibile rifiutata', lambda: carica_conferme(rotto))
        prova('priorita illeggibile intatta', open(rotto).read() == '{non json')
        cfg = os.path.join(d, 'cfg.json')
        with open(cfg, 'w', encoding='utf-8') as f:
            json.dump({'settimane': 6, 'sconosciuta': 1}, f)
        prova('configurazione del progetto', carica_config(cfg)['settimane'] == 6 and carica_config(cfg)['limite_in_corso'] == 5)
        prova('configurazione assente predefinita', carica_config(os.path.join(d, 'no.json')) == CONFIG_PREDEFINITA)
        prova('nessun file temporaneo rimasto', not [n for n in os.listdir(d) if n.endswith('.tmp')])
    falliti = [n for n, ok in esiti if not ok]
    for n in falliti:
        print('FALLITO: ' + n)
    print('autotest: %d/%d superati' % (len(esiti) - len(falliti), len(esiti)))
    return 0 if not falliti else 1


def main(argv=None):
    for flusso in (sys.stdout, sys.stderr):
        try:
            flusso.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError):
            pass
    p = argparse.ArgumentParser(description='Finestra temporale delle scadenze e priorità confermate.')
    p.add_argument('--config', default='.claude/finestra-temporale.json')
    p.add_argument('--scadenze')
    p.add_argument('--priorita')
    p.add_argument('--settimane', type=int)
    p.add_argument('--limite', type=int, help='massimo di voci in corso')
    p.add_argument('--oggi', help='AAAA-MM-GG, per impostazione predefinita la data di sistema')
    p.add_argument('--conferma', help='identificativi in ordine di priorità, separati da virgola')
    uscita = p.add_mutually_exclusive_group()
    uscita.add_argument('--json', action='store_true')
    uscita.add_argument('--breve', action='store_true')
    uscita.add_argument('--gantt', action='store_true')
    p.add_argument('--autotest', action='store_true')
    a = p.parse_args(argv)
    if a.autotest:
        return autotest()
    try:
        cfg = carica_config(a.config)
        oggi = dt.date.fromisoformat(a.oggi) if a.oggi else dt.date.today()
        voci, ignorate = carica_calendario(a.scadenze or cfg['scadenze'])
        percorso_pri = a.priorita or cfg['priorita']
        if a.conferma is not None:
            ids = [i.strip() for i in a.conferma.split(',') if i.strip()]
            scritto = conferma(percorso_pri, ids, voci)
            print('Priorita %s: %s' % ('registrate' if scritto else 'invariate, file non toccato', ', '.join(ids)))
        settimane = a.settimane if a.settimane is not None else cfg['settimane']
        limite = a.limite if a.limite is not None else cfg['limite_in_corso']
        v = vista(voci, carica_conferme(percorso_pri), oggi, int(settimane), ignorate, int(limite))
    except (ErroreIngresso, ValueError, TypeError) as e:
        print('ERRORE: %s' % e, file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(v, ensure_ascii=False, indent=2))
    elif a.breve:
        print(breve(v))
    elif a.gantt:
        print(gantt(v))
    else:
        stampa(v)
    return 0


if __name__ == '__main__':
    sys.exit(main())
