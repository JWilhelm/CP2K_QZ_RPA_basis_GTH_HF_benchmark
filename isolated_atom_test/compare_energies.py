"""Total energy of every isolated-atom run: new file names (data/) against the files of the RPA runs."""
import re
names = [l.strip() for l in open('list.txt') if l.strip()]
energy = {}
for n in names:
    m = re.findall(r'Total energy:\s+(\S+)', open(f'{n}.out').read())
    energy[n] = m[-1] if m else 'stopped with an error'
print(f"{'basis entry':28s} {'new files (Ha)':>22s} {'files of the RPA runs (Ha)':>28s}  identical")
same = 0; pairs = 0
for n in names:
    if n.endswith('_new') and n[:-4] + '_old' in energy:
        a, b = energy[n], energy[n[:-4] + '_old']; pairs += 1; same += a == b
        print(f'{n[:-4]:28s} {a:>22s} {b:>28s}  {a == b}')
print(f'\n{same} of {pairs} identical\n')
for n in names:
    if not n.endswith('_old') and n[:-4] + '_old' not in energy:
        print(f'{n:28s} {energy[n]}')
