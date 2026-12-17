"""Synthetic outcome table for the end-to-end code check (run_all.sh --test). It labels pseudo-types made from
non-descending neurons with random classes; it is never used for a result."""
import sys
import numpy as np
import pandas as pd
neurons = pd.read_csv(sys.argv[1], dtype=str)
types = sorted(neurons['banc_type'].unique())
rng = np.random.default_rng(5)
classes = ['all_legs', 'front_legs', 'hind_legs', 'wings', 'takeoff', 'abdomen', 'neck', 'excluded']
rows = []
for i in range(50):
    k = 2 if i % 10 == 0 else 1
    ts = list(rng.choice(types, size=k, replace=False))
    pc = rng.choice(classes, p=[.3, .2, .08, .12, .08, .1, .02, .1])
    rows.append({'unit': f'U{i:02d}', 'banc_types': ';'.join(ts), 'primary_class': pc,
                 'classes_any': rng.choice(classes[:6]) if i % 3 == 0 else '',
                 'sources': 'Cande2018' if i % 2 else 'Braun2024;Cande2018',
                 'conflict': str(i % 7 == 0), 'high_confidence': str(i % 2 == 0),
                 'no_gal4_control': str(i % 3 == 0), 'exclusion_reason': ''})
pd.DataFrame(rows).to_csv(sys.argv[2], index=False)
print('synthetic outcomes written', len(rows))
