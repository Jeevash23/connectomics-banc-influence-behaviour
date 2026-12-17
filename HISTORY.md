# History

A short dated sequence of the study. Times are the author's local time on 18 October 2026.

| When | What |
| --- | --- |
| 17:02 | Study folder created. BANC's influence code and documentation read (small files only) |
| 17:05 to 17:36 | Two literature searches by language-model assistant sessions, one for prior work (`NOVELTY.md`) and one for outcome sources (`notes/outcome-sources-survey-2026-10-18.md`) |
| 17:26 to 17:40 | Pilot on a cloud machine. BANC's published influence reproduced on non-descending neurons, null builders checked and timed (`pilot/PILOT.md`) |
| 17:43 to 17:54 | End-to-end check of `run/run_all.sh --test` with pseudo-types and random labels (`pilot/endtoend/`) |
| 17:57 | The author approved the protocol as drafted |
| 17:58 | Protocol, extraction rules, code and run scripts frozen (`freeze.json`) |
| 19:49 | Outcome table sealed by the blind extraction (`outcomes/SEALED.json`) |
| 20:32 | Primary run started on one c7a.16xlarge spot machine. Seal and frozen files checked there |
| about 20:34 | Gate G2 passed. Recomputed influence matched the published table to within 1.7×10⁻¹¹ |
| 20:50 | S3 list compiled from the names in BANC's Extended Data Fig. 5e legend and its mapping logged (`results/s3_calibration/SOURCE.md`) |
| 20:52 | All 400 null draws finished, none failed gate G3 |
| 21:13 | Analysis finished |
| 21:32 | S3 run finished. Its other results are identical to the main run's |
| 21:33 | Cloud machine terminated, with the 192 profile files that were not brought back |
| 21:45 | Follow-ups run and `REPORT.md` written and checked by `scripts/check_report.py` |

Later, on 16 December 2026, descriptive post hoc counts were made for the paper (`posthoc/`), and the study was reported as Study 2 of the merged paper. No part of the study was run again.
