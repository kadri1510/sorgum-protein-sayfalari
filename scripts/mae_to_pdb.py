import re, sys, json, os

def read(p):
    return open(p, encoding='utf-8', errors='replace').read()

def split_cts(t):
    # find top-level f_m_ct blocks
    out = []
    i = 0
    while True:
        i = t.find('f_m_ct {', i)
        if i < 0: break
        # brace matching from the '{'
        j = t.index('{', i)
        depth = 0
        k = j
        while True:
            c = t[k]
            if c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0: break
            k += 1
        out.append(t[i:k+1])
        i = k+1
    return out

def tokens(line):
    # mae values: quoted strings or bare
    return re.findall(r'"[^"]*"|\S+', line)

def atom_block(ct):
    m = re.search(r'm_atom\[(\d+)\] \{', ct)
    if not m: return None, None
    start = m.end()
    hdr_end = ct.index(':::', start)
    keys = [l.strip() for l in ct[start:hdr_end].split('\n')
            if l.strip() and not l.strip().startswith('#')]
    body_start = hdr_end + 3
    body_end = ct.index(':::', body_start)
    rows = []
    for line in ct[body_start:body_end].split('\n'):
        line = line.strip()
        if not line: continue
        tk = tokens(line)
        rows.append(tk)
    return keys, rows

def to_pdb(keys, rows, het=False, resname=None, chain=None, start_serial=1):
    ix = {k: i+1 for i, k in enumerate(keys)}  # +1: first col is atom index
    lines = []
    ser = start_serial
    for tk in rows:
        try:
            z = int(tk[ix['i_m_atomic_number']])
        except Exception:
            continue
        if z <= 1:
            continue
        x = float(tk[ix['r_m_x_coord']]); y = float(tk[ix['r_m_y_coord']]); zz = float(tk[ix['r_m_z_coord']])
        rn = (tk[ix['s_m_pdb_residue_name']].strip('"').strip() if 's_m_pdb_residue_name' in ix else '') or (resname or 'LIG')
        an = (tk[ix['s_m_pdb_atom_name']].strip('"') if 's_m_pdb_atom_name' in ix else '')
        an = an.strip() or (tk[ix['s_m_atom_name']].strip('"').strip() if 's_m_atom_name' in ix else 'X')
        ch = (tk[ix['s_m_chain_name']].strip('"').strip() if 's_m_chain_name' in ix else 'A') or 'A'
        if chain: ch = chain
        ri = int(tk[ix['i_m_residue_number']]) if 'i_m_residue_number' in ix else 1
        rec = 'HETATM' if het else 'ATOM  '
        el = ELEM.get(z, 'C')
        nm = an if len(an) >= 4 else (' ' + an).ljust(4)
        lines.append('%s%5d %4s %3s %s%4d    %8.3f%8.3f%8.3f  1.00  0.00          %2s' %
                     (rec, ser % 100000, nm[:4], rn[:3], ch[0], ri, x, y, zz, el.rjust(2)))
        ser += 1
    return lines, ser

ELEM = {1:'H',6:'C',7:'N',8:'O',9:'F',11:'NA',12:'MG',15:'P',16:'S',17:'CL',20:'CA',
        25:'MN',26:'FE',29:'CU',30:'ZN',35:'BR',53:'I'}

def main(mae, out_prot, want_titles, out_dir, tag):
    t = read(mae)
    cts = split_cts(t)
    print(mae, 'cts', len(cts))
    keys, rows = atom_block(cts[0])
    plines, _ = to_pdb(keys, rows)
    open(out_prot, 'w').write('\n'.join(plines) + '\nEND\n')
    print(' receptor atoms', len(plines))
    # ligand cts: title + docking score
    found = {}
    for ct in cts[1:]:
        hdr_end = ct.index(':::')
        kk = [l.strip() for l in ct[:hdr_end].split('\n')[1:] if l.strip()]
        vals_start = hdr_end + 3
        vals_end = ct.index(':::', vals_start)
        vv = tokens(ct[vals_start:vals_end])
        d = dict(zip(kk, vv))
        title = d.get('s_m_title', '').strip('"')
        score = d.get('r_i_docking_score', '')
        if title in want_titles and title not in found:
            ak, ar = atom_block(ct)
            ll, _ = to_pdb(ak, ar, het=True, resname='LIG', chain='Z')
            fn = os.path.join(out_dir, tag + '_lig_' + want_titles[title] + '.pdb')
            open(fn, 'w').write('\n'.join(ll) + '\nEND\n')
            found[title] = (score, len(ll), fn)
    print(json.dumps(found, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    pass
