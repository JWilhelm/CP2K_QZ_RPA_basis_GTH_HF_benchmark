"""Inputs for the test of the new data files: one isolated atom per basis entry of BASIS_QZ_RPA, one SCF step,
once with the new files (POTENTIAL_GTH_HF, name GTH-HF) and once with the files of the 0142 production runs
(POTENTIAL_GTH_HF_REV / ALL_POTENTIALS). Both must give the same energy. Usage: python3 make_name_test.py <BASIS_QZ_RPA>"""
import re
import sys

sys.path.insert(0, "..")
from make_potential_file import POTENTIAL_OF_ELEMENT, ALL_ELECTRON  # noqa: E402

TEMPLATE = """&GLOBAL
  PROJECT {name}
  RUN_TYPE ENERGY
  PRINT_LEVEL LOW
&END GLOBAL
&FORCE_EVAL
  &DFT
    BASIS_SET_FILE_NAME {basis_file}
{potential_files}    UKS
    &MGRID
      CUTOFF 600
      REL_CUTOFF 60
    &END MGRID
    &QS
      METHOD {method}
      EPS_DEFAULT 1.0E-12
    &END QS
    &POISSON
      PERIODIC NONE
      POISSON_SOLVER WAVELET
    &END POISSON
    &SCF
      MAX_SCF 1
      IGNORE_CONVERGENCE_FAILURE
      SCF_GUESS ATOMIC
    &END SCF
    &XC
      &XC_FUNCTIONAL PBE
      &END XC_FUNCTIONAL
    &END XC
  &END DFT
  &SUBSYS
    &CELL
      ABC 10.0 10.0 10.0
      PERIODIC NONE
    &END CELL
    &COORD
      {element} 5.0 5.0 5.0
    &END COORD
    &KIND {element}
      BASIS_SET {basis}
      POTENTIAL {potential}
    &END KIND
  &END SUBSYS
&END FORCE_EVAL
"""
basis_file = sys.argv[1]
entries = [line.split()[:2] for line in open(basis_file) if re.match(r"^[A-Z][a-z]? +QZ-RPA", line)]
names = []
for element, basis in entries:
    ae = element in ALL_ELECTRON
    for variant in ("new", "old"):
        if variant == "new":
            files = "    POTENTIAL_FILE_NAME POTENTIAL_GTH_HF\n"
            potential = "ALL GTH-HF" if ae else "GTH-HF"
        else:
            files = "    POTENTIAL_FILE_NAME POTENTIAL_GTH_HF_REV\n    POTENTIAL_FILE_NAME ALL_POTENTIALS\n"
            potential = "ALL" if ae else "GTH-HF-REV-" + POTENTIAL_OF_ELEMENT[element]
        name = f"{element}_{basis}_{variant}"
        names.append(name)
        open(name + ".inp", "w").write(TEMPLATE.format(name=name, basis_file="BASIS_QZ_RPA", potential_files=files,
                                                       method="GAPW" if ae else "GPW", element=element,
                                                       basis=basis, potential=potential))
# the other spellings of the names: H with GTH-HF-AE, Ca with GTH-HF-q10
for name, element, basis, potential, method in (("H_alias_AE_new", "H", "QZ-RPA-AE", "ALL GTH-HF-AE", "GAPW"),
                                                ("Ca_alias_q10_new", "Ca", "QZ-RPA", "GTH-HF-q10", "GPW"),
                                                ("H_type_from_name_new", "H", "QZ-RPA-AE", "GTH-HF", "GAPW")):
    names.append(name)
    open(name + ".inp", "w").write(TEMPLATE.format(name=name, basis_file="BASIS_QZ_RPA",
                                                   potential_files="    POTENTIAL_FILE_NAME POTENTIAL_GTH_HF\n",
                                                   method=method, element=element, basis=basis, potential=potential))
open("list.txt", "w").write("\n".join(names) + "\n")
print(len(names), "inputs")
