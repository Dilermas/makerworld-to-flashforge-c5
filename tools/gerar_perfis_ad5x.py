#!/usr/bin/env python3
"""Gera assets/ff/ad5x a partir do Flash Studio instalado.

    python3 tools/gerar_perfis_ad5x.py

Em vez de ler os JSON de perfil direto (o fatiador ajusta varios valores ao
carregar), o script pede ao proprio Flash Studio, pela linha de comando, as
configuracoes completas de cada combinacao de impressora + processo +
filamento da AD5X. O que sai em assets/ff/ad5x e o que o fatiador usa num projeto
novo, sem nenhuma alteracao.

Rode de novo sempre que o Flash Studio for atualizado.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor

MODEL = 'Flashforge AD5X'
SUFFIX = '@FF AD5X'
SLOTS = 4          # entradas do IFS
VENDOR = 'Flashforge'
LIBRARY = 'OrcaFilamentLibrary'

# chaves de estado do projeto (o conversor monta; nao sao "perfil")
STATE_KEYS = {
    'different_settings_to_system', 'inherits_group', 'print_settings_id',
    'printer_settings_id', 'filament_settings_id', 'filament_colour',
    'filament_ids', 'name', 'from', 'version', 'print_compatible_printers',
    'filament_colour_type', 'filament_multi_colour', 'filament_map', 'filament_self_index',
    'flush_volumes_matrix', 'flush_volumes_vector', 'compatible_machine_expression_group',
    'compatible_process_expression_group', 'compatible_printers_condition',
}
META_KEYS = {'type', 'name', 'inherits', 'from', 'setting_id', 'instantiation', 'version',
             'is_custom_defined', 'compatible_printers', 'compatible_printers_condition',
             'renamed_from', 'filament_id', 'description'}
# A linha de comando omite estas chaves por filamento; a janela grava.
FILAMENT_GUI_EXTRA = {
    'filament_retract_lift_above': 'nil', 'filament_retract_lift_below': 'nil',
    'filament_retract_lift_enforce': 'nil', 'pellet_flow_coefficient': '0.4157',
    'filament_long_retractions_when_cut': 'nil', 'filament_retraction_distances_when_cut': 'nil',
}

CUBE = [(0, 0, 0), (20, 0, 0), (20, 20, 0), (0, 20, 0), (0, 0, 20), (20, 0, 20), (20, 20, 20), (0, 20, 20)]
FACES = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
         (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]


def find_install():
    exe = [
        '/Applications/Flash Studio.app/Contents/MacOS/Flash Studio',
        os.path.expandvars(r'%ProgramFiles%\FlashForge\Flash Studio\flash-studio.exe'),
    ]
    prof = [
        '/Applications/Flash Studio.app/Contents/Resources/profiles',
        os.path.expandvars(r'%ProgramFiles%\FlashForge\Flash Studio\resources\profiles'),
    ]
    return next((e for e in exe if os.path.isfile(e)), exe[0]), next((p for p in prof if os.path.isdir(p)), prof[0])


def slug(name):
    return re.sub(r'[^A-Za-z0-9.+-]+', '_', name).strip('_') + '.json'


def load(path):
    with open(path, encoding='utf-8-sig') as fh:
        return json.load(fh)


def dump(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write('\n')


def first(v):
    return v[0] if isinstance(v, list) and v else v


class Slicer:
    def __init__(self, exe, work):
        self.exe, self.work, self.n, self.lock = exe, work, 0, threading.Lock()
        self.stl = os.path.join(work, 'cubo.stl')
        with open(self.stl, 'w') as o:
            o.write('solid c\n')
            for face in FACES:
                o.write('facet normal 0 0 0\nouter loop\n')
                for i in face:
                    o.write('vertex %d %d %d\n' % CUBE[i])
                o.write('endloop\nendfacet\n')
            o.write('endsolid c\n')

    def settings(self, machine, process, filaments):
        """Configuracoes completas que o fatiador monta com estes perfis."""
        with self.lock:
            self.n += 1
            out = os.path.join(self.work, f'p{self.n}.json')
        cmd = [self.exe, '--debug', '1', '--datadir', os.path.join(self.work, 'data'),
               '--load-settings', f'{machine};{process}',
               '--load-filaments', ';'.join(filaments),
               '--export-settings', out, self.stl]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if not os.path.isfile(out):
            sys.exit(f'O fatiador nao respondeu ({os.path.basename(process)}):\n{r.stdout[-800:]}{r.stderr[-800:]}')
        data = load(out)
        os.remove(out)
        return data


def main():
    exe, profiles = find_install()
    ap = argparse.ArgumentParser()
    ap.add_argument('--fatiador', default=exe)
    ap.add_argument('--perfis', default=profiles)
    ap.add_argument('--saida', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'ff', 'ad5x'))
    args = ap.parse_args()

    vendor_index = load(os.path.join(args.perfis, VENDOR + '.json'))
    out = os.path.abspath(args.saida)
    work = tempfile.mkdtemp(prefix='ax-perfis-')
    slicer = Slicer(args.fatiador, work)

    # perfis por fabricante: o pai e procurado primeiro no mesmo fabricante e
    # so depois na biblioteca generica (os dois tem arquivos de mesmo nome)
    by_name = {}
    for vend in (LIBRARY, VENDOR):
        for kind in ('machine', 'process', 'filament'):
            for root, _, files in os.walk(os.path.join(args.perfis, vend, kind)):
                for name in files:
                    if not name.endswith('.json'):
                        continue
                    try:
                        d = load(os.path.join(root, name))
                    except ValueError:
                        continue
                    if 'name' in d:
                        by_name[(vend, kind, d['name'])] = d

    def resolved(kind, name, vend=VENDOR):
        """Perfil com a heranca resolvida."""
        if (vend, kind, name) not in by_name:
            vend = LIBRARY if vend == VENDOR else VENDOR
        d = by_name[(vend, kind, name)]
        res = dict(resolved(kind, d['inherits'], vend)) if d.get('inherits') else {}
        res.update(d)
        return res

    # A linha de comando nao resolve "inherits", entao cada perfil e entregue a
    # ela ja com a heranca resolvida.
    flat_dir = os.path.join(work, 'flat')

    def flat_file(kind, name):
        path = os.path.join(flat_dir, kind, slug(name))
        if not os.path.isfile(path):
            d = dict(resolved(kind, name))
            d.pop('inherits', None)
            d['from'] = 'system'
            d['instantiation'] = 'true'
            dump(path, d)
        return path

    raw_machines = [n for n in sorted(n for (v, k, n) in by_name if v == VENDOR and k == 'machine')
                    if re.fullmatch(re.escape(MODEL) + r' [0-9.]+ nozzle', n)]
    raw_processes = [n for (v, k, n) in sorted(by_name) if v == VENDOR and k == 'process' and f'{SUFFIX}' in n + ' '
                     and re.search(re.escape(SUFFIX) + r'( |$)', n)]
    raw_filaments = [n for (v, k, n) in sorted(by_name) if v == VENDOR and k == 'filament'
                     and re.search(re.escape(SUFFIX) + r'( |$)', n)]
    if not raw_machines:
        sys.exit(f'Nenhum perfil da {MODEL} em {args.perfis}')

    def compat(kind, name):
        return resolved(kind, name).get('compatible_printers') or []

    def pick_default_process(wanted, names):
        if wanted in names:
            return wanted
        mm = re.match(r'([0-9.]+)', wanted or '')
        target = float(mm.group(1)) if mm else 0.2
        std = [n for n in names if ' Standard @' in n] or names
        return min(std, key=lambda n: abs(float(re.match(r'([0-9.]+)', n).group(1)) - target))

    machine_profile_keys = set()
    for n in raw_machines:
        machine_profile_keys |= set(resolved('machine', n))
    machine_profile_keys -= META_KEYS

    # ---- quais listas tem uma posicao por filamento
    m0 = next(n for n in raw_machines if first(resolved('machine', n).get('nozzle_diameter')) == '0.4')
    procs0 = [n for n in raw_processes if m0 in compat('process', n)]
    p0 = pick_default_process(resolved('machine', m0).get('default_print_profile'), procs0)
    fils0 = [n for n in raw_filaments if m0 in compat('filament', n)]
    one = slicer.settings(flat_file('machine', m0), flat_file('process', p0), [flat_file('filament', fils0[0])])
    three = slicer.settings(flat_file('machine', m0), flat_file('process', p0), [flat_file('filament', f) for f in fils0[:3]])
    # Com varios filamentos a linha de comando nao estende todas as listas, por
    # isso a relacao das chaves por filamento que a janela grava fica em
    # tools/ref/chaves_por_filamento.json; aqui so se confere que nenhuma faltou.
    known_pf = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ref', 'chaves_por_filamento.json'))
    detected = {
        k for k in one
        if k not in STATE_KEYS and isinstance(one[k], list) and isinstance(three.get(k), list)
        and len(one[k]) == 1 and len(three[k]) == 3}
    if detected - set(known_pf):
        sys.exit(f'Chaves por filamento novas (acrescentar em tools/ref): {sorted(detected - set(known_pf))}')
    per_filament = sorted(k for k in known_pf if k not in FILAMENT_GUI_EXTRA and isinstance(one.get(k), list) and len(one[k]) == 1)
    per_filament_all = sorted(set(per_filament) | set(FILAMENT_GUI_EXTRA))
    per_filament_set = set(per_filament_all)

    machines, processes, filaments = [], [], []
    machine_keys, process_keys = set(), set()
    if os.path.isdir(out):
        shutil.rmtree(out)

    for name in raw_machines:
        mr = resolved('machine', name)
        nozzle = str(first(mr.get('nozzle_diameter')))
        m_path = flat_file('machine', name)
        m_filaments = [n for n in raw_filaments if name in compat('filament', n)]
        m_processes = [n for n in raw_processes if name in compat('process', n)]
        default_process = pick_default_process(mr.get('default_print_profile'), m_processes)
        default_filament = next((n for n in m_filaments if n.startswith('Flashforge PLA Basic ')), m_filaments[0])
        p_default = flat_file('process', default_process)

        with ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(lambda n: slicer.settings(m_path, p_default, [flat_file('filament', n)]), m_filaments))
        for fname, s in zip(m_filaments, results):
            if s['filament_settings_id'] != [fname]:
                sys.exit(f"Filamento inesperado: {s['filament_settings_id']} != {fname}")
            fr = resolved('filament', fname)
            flat = {}
            for k in per_filament:
                v = s.get(k)
                if not isinstance(v, list) or len(v) != 1:
                    sys.exit(f'Lista por filamento inesperada: {k} em {fname}: {v!r}')
                flat[k] = v
            for k, v in FILAMENT_GUI_EXTRA.items():
                flat.setdefault(k, [str(first(fr[k]))] if k in fr else [v])
            rel = 'filament/' + slug(fname)
            dump(os.path.join(out, rel), flat)
            filaments.append({
                'name': fname, 'type': str(first(flat.get('filament_type', ''))),
                'vendor': str(first(flat.get('filament_vendor', ''))),
                'filamentId': str(fr.get('filament_id', '')),
                'compatiblePrinters': [name], 'file': rel,
            })

        f_default = flat_file('filament', default_filament)
        with ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(lambda n: slicer.settings(m_path, flat_file('process', n), [f_default]), m_processes))
        for pname, s in zip(m_processes, results):
            mk = {k for k in s if k in machine_profile_keys and k not in STATE_KEYS and k not in per_filament_set}
            flat = {k: v for k, v in s.items()
                    if k not in mk and k not in STATE_KEYS and k not in per_filament_set}
            process_keys |= set(flat)
            rel = 'process/' + slug(pname)
            dump(os.path.join(out, rel), flat)
            processes.append({
                'name': pname, 'layerHeight': str(s.get('layer_height')),
                'compatiblePrinters': [name], 'file': rel,
            })
            if pname == default_process:
                machine_keys |= mk
                rel_m = 'machine/' + slug(name)
                dump(os.path.join(out, rel_m), {k: s[k] for k in s if k in mk})
                machines.append({
                    'name': name, 'model': MODEL, 'nozzle': nozzle, 'file': rel_m,
                    'filamentSuffix': SUFFIX, 'extruders': 1, 'slots': SLOTS,
                    'printableArea': s.get('printable_area'),
                    'printableHeight': s.get('printable_height'),
                    'defaultProcess': default_process,
                    'defaultFilament': default_filament,
                    'defaultBedType': mr.get('default_bed_type') or s.get('curr_bed_type'),
                })

    # ordem das chaves e valores que so a janela grava: tirados de um projeto
    # da AD5X salvo pela janela do Flash Studio (tools/ref/janela.json)
    ref = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ref', 'janela.json'))
    defaults = dict(ref['extras'])
    dump(os.path.join(out, 'defaults.json'), defaults)
    for k in defaults:                      # o valor da janela vale sobre o da linha de comando
        for rel in [p['file'] for p in processes] + [m['file'] for m in machines]:
            path = os.path.join(out, rel)
            d = load(path)
            if k in d:
                d.pop(k)
                dump(path, d)
    process_keys -= set(defaults)
    machine_keys -= set(defaults)
    order = [k for k in ref['order'] if k != 'inherits_group']
    order += sorted((set(one) | STATE_KEYS | per_filament_set) - set(order) - {'inherits_group'})

    index = {
        'generatedFrom': {
            'slicer': 'Flash Studio',
            'profilesVersion': vendor_index.get('version'),
            'application': ref['application'],
            'orcaSlicerVersion': one.get('version'),
            'projectVersion': ref['version'],
            'sliceInfoVersion': ref['version'],
            'sliceInfoOrcaVersion': one.get('version'),
        },
        'machines': machines,
        'processes': processes,
        'filaments': filaments,
        'keys': {
            'machine': sorted(machine_keys),
            'process': sorted(process_keys - machine_keys),
            'filament': per_filament_all,
            'projectOrder': order,
        },
    }
    dump(os.path.join(out, 'index.json'), index)
    shutil.rmtree(work, ignore_errors=True)

    print(index['generatedFrom'])
    print(f"maquinas {len(machines)} | processos {len(processes)} | filamentos {len(filaments)} | consultas {slicer.n}")
    print(f"chaves: maquina {len(machine_keys)}, processo {len(process_keys - machine_keys)}, por filamento {len(per_filament_all)}, so da janela {len(defaults)}")


if __name__ == '__main__':
    main()
