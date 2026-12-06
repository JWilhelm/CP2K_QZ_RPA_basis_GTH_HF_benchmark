"""For every RPA run: compare the basis and potential entries it used with data/BASIS_QZ_RPA and data/POTENTIAL_GTH_HF."""
import glob, re, sys, os
DATA = 'data'  # run from the top folder of this repository

def to_number(x):
    try: return float(x)
    except ValueError: return x  # placeholder entries such as NA

def read_blocks(path):
    """(element, every name) -> list of number tuples of the entry"""
    lines = [l.split('#')[0].rstrip() for l in open(path)]
    blocks, cur, key = {}, [], None
    for l in lines:
        p = l.split()
        if not p: continue
        if re.match(r'^[A-Z][a-z]?$', p[0]) and len(p) >= 2 and not re.match(r'^[-0-9.]', p[1]):
            if key: 
                for n in key[1]: blocks[(key[0], n.upper())] = cur
            key, cur = (p[0], p[1:]), []
        elif key:
            cur.append(tuple(to_number(x) for x in p))
    if key:
        for n in key[1]: blocks[(key[0], n.upper())] = cur
    return blocks

new_basis = read_blocks(f'{DATA}/BASIS_QZ_RPA')
new_pot = read_blocks(f'{DATA}/POTENTIAL_GTH_HF')
# old potential name -> new potential name
def new_pot_name(el, old):
    if old.upper() == 'ALL': return 'GTH-HF-AE'
    m = re.match(r'GTH-HF-REV-(q\d+)', old, re.I)
    return f'GTH-HF-{m.group(1)}'.upper()

bad = 0
for inp in sorted(glob.glob('crystals/*/*.inp')):
    d = os.path.dirname(inp); txt = open(inp).read().replace('"', '')
    bfiles = re.findall(r'BASIS_SET_FILE_NAME\s+(\S+)', txt)
    pfiles = re.findall(r'POTENTIAL_FILE_NAME\s+(\S+)', txt)
    old_b = {}
    for bfile in reversed(bfiles):  # CP2K takes an entry from the first file in which it finds it
        old_b.update(read_blocks(f'files_used_in_the_runs/{bfile}'))
    for kind in re.findall(r'&KIND\s+(\S+)(.*?)&END KIND', txt, re.S):
        el = kind[0]; body = kind[1]
        bname = re.search(r'BASIS_SET\s+(?:ORB\s+)?(\S+)', body).group(1)
        pot = re.search(r'POTENTIAL\s+(.+)', body).group(1).split()
        pold = pot[-1] if pot[0].upper() != 'ALL' or len(pot) > 1 else 'ALL'
        pfile = 'ALL_POTENTIALS' if pot[0].upper() == 'ALL' else 'POTENTIAL_GTH_HF_REV'
        okb = old_b[(el, bname.upper())] == new_basis.get((el, bname.upper().replace('-B010', '')))  # QZ-RPA-AE-b010: test name of QZ-RPA-AE
        if pfile == 'ALL_POTENTIALS':
            okp = 'AE'  # bare Coulomb: format checked in the name test
        else:
            old_p = read_blocks(f'files_used_in_the_runs/{pfile}')[(el, pold.upper())]
            okp = old_p == new_pot.get((el, new_pot_name(el, pold)))
        if not okb or okp is False: bad += 1
        print(f'{os.path.basename(inp):22s} {el:3s} {bname:14s} basis_identical={okb}  {pold:22s} -> {new_pot_name(el,pold):12s} potential_identical={okp}')
print('entries differing:', bad)
