# RPA lattice constants with the QZ-RPA basis sets and GTH-HF potentials of CP2K

This repository holds the calculations behind the CP2K data files `data/BASIS_QZ_RPA` (75 quadruple-zeta basis sets for RPA of crystals, H–Rn without La–Lu) and `data/POTENTIAL_GTH_HF` (the 71 Hartree-Fock GTH potentials and all-electron entries these basis sets need): RPA cell optimisations of 19 cubic crystals, and two checks that the files in `data/` contain the same numbers as the files used in these calculations.

## Result

The RPA lattice constants deviate from the measured ones without zero-point and thermal expansion by 0.48 % on average (mean absolute deviation over the 18 crystals for which such a value exists; largest deviations Xe +1.05 % and AgCl +0.98 %). In the same benchmark, plane-wave PAW RPA values from the literature deviate by 0.60 %, r2SCAN+rVV10 by about 0.7 % and triple-zeta basis sets for RPA by 1.1–1.3 %.

| Crystal | Structure | k mesh | a (RPA) (Å) | a (exp., static) (Å) | Deviation (%) |
|---|---|---|---|---|---|
| Ne | fcc | 8x8x8 | 4.3151 | 4.30 | +0.35 |
| Ar | fcc | 8x8x8 | 5.2935 | 5.25 | +0.83 |
| Kr | fcc | 6x6x6 | 5.6693 | 5.63 | +0.70 |
| Xe | fcc | 6x6x6 | 6.1711 | 6.1067 | +1.05 |
| LiH | rocksalt | 10x10x10 | 3.9811 | 3.9785 | +0.07 |
| Be₂C | antifluorite | 10x10x10 | 4.3250 | 4.3133 | +0.27 |
| BP | zincblende | 6x6x6 | 4.5352 | 4.523 | +0.27 |
| Si | diamond | 6x6x6 | 5.4196 | 5.421 | −0.03 |
| MgS | rocksalt | 8x8x8 | 5.1639 | 5.1715 | −0.15 |
| KBr | rocksalt | 6x6x6 | 6.5520 | 6.5225 | +0.45 |
| RbF | rocksalt | 6x6x6 | 5.6174 | 5.5856 | +0.57 |
| RbI | rocksalt | 6x6x6 | 7.2961 | 7.2526 | +0.60 |
| CsI | CsCl | 6x6x6 | 4.5218 | 4.4910 | +0.69 |
| AgCl | rocksalt | 6x6x6 | 5.5355 | 5.4816 | +0.98 |
| CuCl | zincblende | 6x6x6 | 5.4162 | 5.4080 | +0.15 |
| TlBr | CsCl | 6x6x6 | 3.9578 | 3.9761 | −0.46 |
| GaAs | zincblende | 6x6x6 | 5.6738 | 5.6397 | +0.60 |
| CdTe | zincblende | 6x6x6 | 6.4992 | 6.4736 | +0.40 |
| AlSb* | zincblende | 6x6x6 | 6.1513 | 6.128* | +0.38* |

a is the conventional cubic lattice constant. *AlSb: no value without zero-point and thermal expansion exists; the measured lattice constant is given and AlSb is not part of the mean. `table.csv` has all columns (cutoff, measured value, zero-point and thermal expansion, source).

The 19 crystals are all crystals of a running series of 76 whose RPA cell optimisation has finished with these settings; none was left out.

## Settings

Cell optimisation (`CELL_OPT`, `KEEP_SPACE_GROUP`, `PRESSURE_TOLERANCE` 10 bar) with the analytic RPA stress tensor; RPA and exact exchange on PBE orbitals with `RI_RS_RPA` and k-points (Monkhorst-Pack meshes of the table, primitive cells), `AUTO_RI` with `RI_AO_RATIO` 3, `RS_AO_RATIO` 16, plane-wave cutoff 1000 Ry (2400 Ry for MgS and AlSb, needed for Mg q10 and Al q11). The calculations were done with a development version of CP2K with the RPA stress tensor (revision printed in the outputs).

## File names

The calculations were done before the files got their final names. The numbers are the same:

- `BASIS_QZ_RPA_ALL_b0.10_v2` (18 crystals), `BASIS_QZ_RPA_ALL_b0.10_v5_5dec2026` (LiH) → `data/BASIS_QZ_RPA`, basis set names unchanged.
- `POTENTIAL_GTH_HF_REV` with `GTH-HF-REV-q<n>` and `GTH-HF-REV-q<n>-rev2` → `data/POTENTIAL_GTH_HF` with `GTH-HF-q<n>`.
- `ALL_POTENTIALS` with `POTENTIAL ALL` (H, Li, Be) → `data/POTENTIAL_GTH_HF` with `POTENTIAL ALL GTH-HF`.

## Checks

- `check_entries/`: every basis set and potential entry used in the 19 calculations (33 element entries) is compared with `data/BASIS_QZ_RPA` and `data/POTENTIAL_GTH_HF`. All are identical, number by number (`result.txt`). The all-electron entries are a bare Coulomb potential in both files.
- `isolated_atom_test/`: for each of the 75 basis sets an isolated atom (PBE, one SCF step, GAPW for all-electron) is computed with the files in `data/` and with the files of the RPA calculations. 75 of 75 total energies are identical to all 14 printed decimals (`energies.txt`). The names `ALL GTH-HF-AE` and `GTH-HF-q10` give the same energies as `ALL GTH-HF` and `GTH-HF`; `POTENTIAL GTH-HF` without `ALL` for all-electron H stops with an error. The data files of this test had the same entries as `data/` and a shorter comment header.

## Folders

- `crystals/<name>/`: input, output and final cell (cif) of each RPA cell optimisation.
- `data/`: `BASIS_QZ_RPA` and `POTENTIAL_GTH_HF` as in CP2K.
- `files_used_in_the_runs/`: basis set and potential files read by the 19 calculations.
- `check_entries/`: `check_basis_and_potential_entries.py`, `result.txt`.
- `isolated_atom_test/`: inputs and outputs, `make_name_test.py` (writes the inputs), `run_login.sh` (runs them), `compare_energies.py`, `energies.txt`.
- `table.csv`: the table above with all columns.

## Source of the lattice constants without zero-point and thermal expansion

- Ne, Ar, Kr, BP: Klimeš et al., J. Chem. Phys. 143, 102816 (2015).
- Si: Harl, Schimka, Kresse, Phys. Rev. B 81, 115126 (2010).
- Xe, LiH, Be₂C, MgS, KBr, RbF, RbI, CsI, AgCl, CuCl, TlBr, GaAs, CdTe: measured room-temperature lattice constant minus zero-point and thermal expansion from quasi-harmonic PBE-D3(BJ) phonon calculations with CP2K (this work).
