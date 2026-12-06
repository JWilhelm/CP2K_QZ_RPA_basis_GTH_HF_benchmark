# RPA lattice constants with the QZ-RPA basis sets and GTH-HF potentials of CP2K

This repository holds the calculations behind the CP2K data files `data/BASIS_QZ_RPA` (75 quadruple-zeta basis sets for RPA of crystals, H–Rn without La–Lu) and `data/POTENTIAL_GTH_HF` (the 71 Hartree-Fock GTH potentials and all-electron entries these basis sets need): RPA cell optimisations of 48 crystals with 57 lattice parameters, and two checks that the files in `data/` contain the same numbers as the files used in these calculations.

## Result

The RPA lattice parameters deviate by 0.51 % on average from experiment with zero-point vibration and thermal expansion removed (mean absolute deviation over 54 lattice parameters; 0.38 % over the 38 cubic and 0.79 % over the 16 non-cubic ones). The largest deviations are PbO *c* −1.62 %, PbO *a* +1.51 %, PbI₂ *c* +1.50 %, PtS₂ *c* +1.46 % and Xe +1.05 %.

![Deviation of the RPA lattice parameters from experiment without zero-point vibration and thermal expansion](figure/rpa_lattice_constant_deviation.png)

The 48 crystals are 40 cubic crystals and 8 non-cubic ones: PbI₂, PtS₂, SnS₂, SnSe₂, ZrSe₂ and h-BN (*a*, *c* each), black phosphorus (*a*, *b*, *c*) and PbO litharge (*a*, *c*).

Three lattice parameters are not part of the mean because no experimental value without zero-point vibration and thermal expansion exists for them. Their deviation from the measured value is AlSb +0.38 %, Mg₂Si −0.97 % and SnSe₂ *c* −0.60 %.

Mean absolute deviation of other methods from the same experimental values, each over those of the 54 lattice parameters for which the method has a value (number in brackets):

| Method | Mean absolute deviation (%) |
|---|---|
| RPA, this work (54) | 0.51 |
| PAW RPA, literature (14) | 0.58 |
| r2SCAN+rVV10 (51) | 0.85 |
| r2SCAN-D4 (51) | 0.92 |
| rev-vdW-DF2 (51) | 1.34 |
| PBE-D3 (50) | 1.45 |
| r2SCAN (50) | 1.74 |

The DFT values are CP2K cell optimisations with the UZH TZV2P-MOLOPT basis sets (r2SCAN functionals with the SCAN pseudopotentials). There are no DFT values for Si, SiC and BP, and none for LiH with PBE-D3 and r2SCAN.

The 48 crystals are all crystals of a running series whose RPA cell optimisation has converged by the CP2K criterion as of 6 Dec 2026. Still running or not converged by the CP2K criterion, and therefore not included: Bi₂Se₃, Bi₂Te₃, C (diamond), ScF₃, c-BN, MgO, PdO, ice XI, brucite, XeF₂, InSe, BiI₃, GaS, GaSe, MoS₂, MoSe₂, MoTe₂, WS₂, WSe₂, RuS₂, CO₂, α-quartz, KTaO₃, BaZrO₃, BaHfO₃, MoO₃.

## Table of all lattice parameters

`table.csv` has one row for each of the 57 lattice parameters, with the columns:

- `crystal`, `lattice_parameter` (a, b or c; a of a cubic crystal is the conventional cubic lattice constant), `structure`.
- `k_mesh`, `cutoff_Ry`: Monkhorst-Pack mesh and plane-wave cutoff of the calculation.
- `RPA_A`: RPA lattice parameter in Å.
- `experiment_A`: measured lattice parameter in Å.
- `experiment_without_zero_point_and_thermal_expansion_A`: measured lattice parameter with zero-point vibration and thermal expansion removed, in Å.
- `deviation_percent`: deviation of the RPA value from the experimental value without zero-point vibration and thermal expansion.
- `deviation_from_measured_percent`: deviation of the RPA value from the measured value, only for the three lattice parameters without a corrected value.
- `source_of_corrected_value`: where the experimental value without zero-point vibration and thermal expansion comes from.
- `final_pressure_deviation_with_space_group_constraint_bar`: the value CP2K tests against `PRESSURE_TOLERANCE` 10 bar in the last step; at most 6.7 bar for all 48 crystals.
- `final_pressure_deviation_without_constraint_bar`: the same pressure deviation of the last step without the space group constraint.

## Settings

Cell optimisation (`CELL_OPT`, `KEEP_SPACE_GROUP`, `PRESSURE_TOLERANCE` 10 bar) with the analytic RPA stress tensor; RPA and exact exchange on PBE orbitals (RPA+EXX@PBE) with `RI_RS_RPA` and k-points (Monkhorst-Pack meshes of `table.csv`: 6x6x6 to 10x10x10 for the cubic crystals, 6x6x4 to 10x10x6 for the layered ones), `AUTO_RI` with `RI_AO_RATIO` 3, `RS_AO_RATIO` 16. The plane-wave cutoff is 1000 Ry, and 2400 Ry for the eight crystals with Al, Mg or Na (AlAs, AlP, AlSb, Mg₂Ge, Mg₂Si, MgS, NaCl, NaF). The calculations were done with a development version of CP2K with the RPA stress tensor (revision printed in the outputs).

## File names

The calculations were done before the files got their final names. The numbers are the same:

- `BASIS_QZ_RPA_ALL_b0.10_v2` (most crystals), `BASIS_QZ_RPA_ALL_b0.10_v4_4dec2026` (LiF), `BASIS_QZ_RPA_ALL_b0.10_v5_5dec2026` (LiH), `BASIS_QZ_RPA_LiBe_b010_test` (LiCl) → `data/BASIS_QZ_RPA`. The basis set names are unchanged, except that the Li entry of the LiCl calculation is named `QZ-RPA-AE-b010`; it is numerically identical to Li `QZ-RPA-AE`.
- `POTENTIAL_GTH_HF_REV` with `GTH-HF-REV-q<n>` and `GTH-HF-REV-q<n>-rev2` → `data/POTENTIAL_GTH_HF` with `GTH-HF-q<n>`.
- `ALL_POTENTIALS` with `POTENTIAL ALL` (H, Li, Be) → `data/POTENTIAL_GTH_HF` with `POTENTIAL ALL GTH-HF`.

## Checks

- `check_entries/`: every basis set and potential entry used in the 48 calculations is compared with `data/BASIS_QZ_RPA` and `data/POTENTIAL_GTH_HF`. All are identical, number by number (`result.txt`, last line "entries differing: 0"). The all-electron entries are a bare Coulomb potential in both files.
- `isolated_atom_test/`: for each of the 75 basis sets an isolated atom (PBE, one SCF step, GAPW for all-electron) is computed with the files in `data/` and with the files of the RPA calculations. 75 of 75 total energies are identical to all 14 printed decimals (`energies.txt`). The names `ALL GTH-HF-AE` and `GTH-HF-q10` give the same energies as `ALL GTH-HF` and `GTH-HF`; `POTENTIAL GTH-HF` without `ALL` for all-electron H stops with an error. The data files of this test had the same entries as `data/` and a shorter comment header.

## Folders

- `crystals/<name>/`: input, output and final cell (cif) of each RPA cell optimisation.
- `data/`: `BASIS_QZ_RPA` and `POTENTIAL_GTH_HF` as in CP2K.
- `files_used_in_the_runs/`: basis set and potential files read by the 48 calculations.
- `check_entries/`: `check_basis_and_potential_entries.py`, `result.txt`, and `build_repo.py`, the script that filled `crystals/` and `table.csv`.
- `isolated_atom_test/`: inputs and outputs, `make_name_test.py` (writes the inputs), `run_login.sh` (runs them), `compare_energies.py`, `energies.txt`.
- `figure/`: `rpa_lattice_constant_deviation.png` and `.pdf`, made by `plot_rpa_deviation.py` from `table.csv`.
- `table.csv`: all 57 lattice parameters, columns as listed above.

## Source of the lattice parameters without zero-point vibration and thermal expansion

- Ne, Ar, Kr, BP: Klimeš et al., J. Chem. Phys. 143, 102816 (2015).
- Si, SiC: Harl, Schimka, Kresse, Phys. Rev. B 81, 115126 (2010).
- All others: measured lattice parameter minus zero-point and thermal expansion from quasi-harmonic PBE-D3(BJ) phonon calculations with CP2K (this work).
