"""Fill ../repo with the converged RPA cell optimisations of 0142 (6 Dec 2026 evening): crystals/<name>/ (input, output, CIF of
the final cell), files_used_in_the_runs/, table.csv. Run from this folder."""
import csv, json, os, re, shutil, sys
S = "/tmp/claude-1000/s/436038438155/scratchpad/fetch47"
REPO = "../repo"
EVEN = "../../../0142_rpa_benchmark_round1/summary_6dec_evening/converged_crystals.csv"
J = "../../../0166_element_coverage_qz_rpa/lattice_parameters_and_mean_absolute_errors.json"
sys.path.insert(0, "../../../0142_rpa_benchmark_round1/summary_6dec/report")
os.chdir("../../../0142_rpa_benchmark_round1/summary_6dec/report"); from lattice_table_columns import table_rows; os.chdir(os.path.dirname(os.path.abspath(__file__)))
structure = {(r["crystal"], r["label"]): r["structure"] for r in table_rows}
json_entries = {(e["crystal"], e["label"]): e for e in json.load(open(J))["entries"]}
KLIMES = "Klimeš et al., J. Chem. Phys. 143, 102816 (2015)"
HARL = "Harl, Schimka, Kresse, Phys. Rev. B 81, 115126 (2010)"
OWN = "measured value minus zero-point and thermal expansion from quasi-harmonic PBE-D3(BJ) phonons (CP2K)"
name_of = {"PbO_litharge": "PbO_litharge", "black_p": "black_P", "h_bn": "h-BN"}
rows = list(csv.DictReader(open(EVEN)))
shutil.rmtree(f"{REPO}/crystals"); os.makedirs(f"{REPO}/crystals")
for f in ("BASIS_QZ_RPA_ALL_b0.10_v4_4dec2026", "BASIS_QZ_RPA_LiBe_b010_test"):
    if not os.path.exists(f"{REPO}/files_used_in_the_runs/{f}"): shutil.copyfile(f"{S}/noctua/{f}", f"{REPO}/files_used_in_the_runs/{f}")
out, done = [], set()
for r in rows:
    cr, proj = r["crystal"], r["project"]
    name = name_of.get(cr, cr)
    src = f"{S}/{r['cluster'].lower()}"
    inp = open(f"{src}/{proj}.inp").read()
    if cr not in done:
        d = f"{REPO}/crystals/{name}"; os.makedirs(d)
        shutil.copy(f"{src}/{proj}.inp", f"{d}/{name}.inp"); shutil.copy(f"{src}/{proj}.out", f"{d}/{name}.out")
        cif = [f for f in os.listdir(src) if f.startswith(proj + "-FINAL") and f.endswith(".cif")]
        assert len(cif) == 1, (proj, cif)
        shutil.copy(f"{src}/{cif[0]}", f"{d}/{name}_final_cell.cif"); done.add(cr)
    k = re.search(r'SCHEME\s+"?MONKHORST-PACK"?\s+"?(\d+)"?\s+"?(\d+)"?\s+"?(\d+)', inp)
    kmesh = "x".join(k.groups())
    cutoff = str(int(float(re.search(r"^\s*CUTOFF\s+(\S+)", inp, re.M).group(1))))
    e = json_entries.get((cr, r["label"]))
    static = r["experiment_static"]
    if static == "-": source = "no corrected value"
    elif cr in ("Ne", "Ar", "Kr", "BP"): source = KLIMES
    elif cr in ("Si", "SiC"): source = HARL
    else: source = OWN
    out.append(dict(crystal=name, lattice_parameter=r["label"], structure=structure[(cr, r["label"])], k_mesh=kmesh, cutoff_Ry=cutoff,
                    RPA_A=r["rpa"], experiment_A=r["experiment"], experiment_without_zero_point_and_thermal_expansion_A=static,
                    deviation_percent=r["deviation_percent"] if static != "-" else "",
                    deviation_from_measured_percent=r["deviation_percent"] if static == "-" else "",
                    source_of_corrected_value=source))
    t = open(f"{REPO}/crystals/{name}/{name}.out").read()  # last values of the cell optimisation; CP2K tests the one with constraint
    out[-1]["final_pressure_deviation_with_space_group_constraint_bar"] = f"{float(re.findall(r'Pressure deviation with constraint \[bar\]\s+(\S+)', t)[-1]):.1f}"
    out[-1]["final_pressure_deviation_without_constraint_bar"] = f"{float(re.findall(r'Pressure deviation without constraint \[bar\]\s+(\S+)', t)[-1]):.1f}"
with open(f"{REPO}/table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(done), "crystals", len(out), "lattice parameters")
