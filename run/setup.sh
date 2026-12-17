#!/usr/bin/env bash
# P5 primary run: box setup. Runs on the EC2 machine, never on the laptop.
# The package versions are the ones the pilot used (pilot/out/env-versions.txt).
set -euo pipefail
cd ~
sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq time bzip2 unzip >/dev/null
curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj bin/micromamba
export MAMBA_ROOT_PREFIX=~/mamba
~/bin/micromamba create -y -q -p ~/env -c conda-forge python=3.12.15 petsc=3.26.0 slepc=3.26.0 \
  petsc4py=3.26.0 slepc4py=3.26.0 numpy=2.5.4 scipy=1.18.1 pandas=3.0.6 pyarrow=25.0.0 bidict=0.24.1
mkdir -p ~/work/p5/results
~/bin/micromamba list -p ~/env > ~/work/p5/results/env-versions.txt
mkdir -p ~/cic && cd ~/cic
curl -s -L -o cic.zip "https://zenodo.org/api/records/17693838/files/DrugowitschLab/ConnectomeInfluenceCalculator-v0.4.zip/content"
echo "f6dbcdc255405040290c02893a512fc0  cic.zip" | md5sum -c -
echo "0c41b8170a583ffe0e045ef4bd71d7e898e08c6744f0883b05930c2e9e9bbcbc  cic.zip" | sha256sum -c -
unzip -q -o cic.zip
ls -d ~/cic/DrugowitschLab-ConnectomeInfluenceCalculator-*/ > ~/cic/path.txt
echo SETUP-DONE
