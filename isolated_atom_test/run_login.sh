#!/bin/bash
module --force purge >/dev/null 2>&1; module load DefaultModules toolchain/foss/2025b >/dev/null 2>&1
R=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_p17; RT=$R/runtime_p18_1514dce3d2
export CP2K_DATA_DIR=$R/tree/source/data OMP_NUM_THREADS=1 LD_LIBRARY_PATH=$RT:$LD_LIBRARY_PATH
while read f; do [ -s $f.out ] && grep -q "PROGRAM ENDED" $f.out && continue; nice mpirun -n 4 $RT/cp2k.psmp -i $f.inp -o $f.out > $f.log 2>&1 < /dev/null; done < list.txt
echo ALLDONE > done.flag
