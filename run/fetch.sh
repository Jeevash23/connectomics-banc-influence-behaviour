#!/usr/bin/env bash
# P5 primary run: data. Runs on the EC2 machine only. Public SJCABS bucket (BANC v888, CC BY 4.0).
# Every file must match the SHA-256 recorded in the pilot; a mismatch stops the run.
set -euo pipefail
B=https://storage.googleapis.com/lee-lab_brain-and-nerve-cord-fly-connectome/compiled_data/banc_888
mkdir -p ~/data && cd ~/data
get() { [ -s "$2" ] || curl -s -f -L -o "$2" "$1"; }
get $B/banc_888_proofread_influence.sqlite banc_888_proofread_influence.sqlite
get $B/banc_888_meta.feather banc_888_meta.feather
get $B/influence/influence_all_to_effector_subclass.parquet influence_all_to_effector_subclass.parquet
get $B/banc_888_synapses_v2_enriched.parquet banc_888_synapses_v2_enriched.parquet
cat > expected.sha256 <<'H'
9fd03b11d6e2388cff3dce66ebae0731c227c2a0c9675de9ca94ecf44f062ba0  banc_888_proofread_influence.sqlite
86ccf5df0c67419f8c5f43e93a7ed38d23a080e9f7fde26737290252f3780098  banc_888_meta.feather
db8ead02840ae484651db6bf788ef47c50954b57015724c88928b652649eac2f  influence_all_to_effector_subclass.parquet
e75d1430089a55ef0e2eb40ba88803d0ddc59175c98af03ba78ef58d26832092  banc_888_synapses_v2_enriched.parquet
H
sha256sum -c expected.sha256 | tee ~/work/p5/results/fetch-check.txt
echo FETCH-DONE
