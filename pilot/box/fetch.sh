#!/usr/bin/env bash
# P5 pilot data fetch. Runs on the EC2 machine only; nothing here touches the laptop's connection.
# Public SJCABS bucket (BANC v888, CC BY 4.0) plus the Dataverse copy of the meta table (doi:10.7910/DVN/7WTH1N).
set -euo pipefail
B=https://storage.googleapis.com/lee-lab_brain-and-nerve-cord-fly-connectome/compiled_data/banc_888
mkdir -p ~/data && cd ~/data
get() { [ -s "$2" ] || curl -s -f -L -o "$2" "$1"; }
get $B/banc_888_proofread_influence.sqlite banc_888_proofread_influence.sqlite
get $B/banc_888_meta.feather banc_888_meta.feather
get $B/influence/influence_all_to_effector_subclass.parquet influence_all_to_effector_subclass.parquet
get $B/influence/all_to_all/chunk_0100.parquet chunk_0100.parquet
get https://dataverse.harvard.edu/api/access/datafile/14033740 banc_888_meta_dataverse.feather
get $B/banc_888_synapses_v2_enriched.parquet banc_888_synapses_v2_enriched.parquet
# hashes recorded by the 18 Oct AWS pilot (BANC-FINDINGS.md); a mismatch is reported, not fatal
cat > expected.sha256 <<'H'
9fd03b11d6e2388cff3dce66ebae0731c227c2a0c9675de9ca94ecf44f062ba0  banc_888_proofread_influence.sqlite
86ccf5df0c67419f8c5f43e93a7ed38d23a080e9f7fde26737290252f3780098  banc_888_meta.feather
db8ead02840ae484651db6bf788ef47c50954b57015724c88928b652649eac2f  influence_all_to_effector_subclass.parquet
H
sha256sum -c expected.sha256 | tee ~/work/p5/pilot/out/fetch-check.txt || true
ls -l --time-style=+ | tee -a ~/work/p5/pilot/out/fetch-check.txt
sha256sum *.feather *.parquet *.sqlite | tee ~/work/p5/pilot/out/fetch-sha256.txt
echo FETCH-DONE
