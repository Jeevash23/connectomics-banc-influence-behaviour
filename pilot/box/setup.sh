#!/usr/bin/env bash
# P5 pilot box setup. Runs on the EC2 machine, never on the laptop.
# Installs PETSc/SLEPc and their Python wrappers from conda-forge (the route the calculator's README recommends),
# fetches ConnectomeInfluenceCalculator v0.4 from Zenodo 17693838 and checks its MD5 and SHA-256.
set -euo pipefail
cd ~
sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq time bzip2 unzip >/dev/null
curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj bin/micromamba
export MAMBA_ROOT_PREFIX=~/mamba
~/bin/micromamba create -y -q -p ~/env -c conda-forge python=3.12 petsc4py slepc4py numpy scipy pandas pyarrow bidict
~/bin/micromamba list -p ~/env > ~/work/p5/pilot/out/env-versions.txt
mkdir -p ~/cic && cd ~/cic
curl -s -L -o cic.zip "https://zenodo.org/api/records/17693838/files/DrugowitschLab/ConnectomeInfluenceCalculator-v0.4.zip/content"
echo "f6dbcdc255405040290c02893a512fc0  cic.zip" | md5sum -c -
echo "0c41b8170a583ffe0e045ef4bd71d7e898e08c6744f0883b05930c2e9e9bbcbc  cic.zip" | sha256sum -c -
unzip -q -o cic.zip
ls -d ~/cic/DrugowitschLab-ConnectomeInfluenceCalculator-*/ > ~/cic/path.txt
OMP_NUM_THREADS=1 PYTHONPATH=$(cat ~/cic/path.txt) ~/env/bin/python -c "import petsc4py, slepc4py, numpy, scipy, pandas, pyarrow; from InfluenceCalculator import InfluenceCalculator; print('petsc4py', petsc4py.__version__, 'slepc4py', slepc4py.__version__, 'numpy', numpy.__version__, 'scipy', scipy.__version__, 'pandas', pandas.__version__, 'pyarrow', pyarrow.__version__)" | tee -a ~/work/p5/pilot/out/env-versions.txt
echo SETUP-DONE
