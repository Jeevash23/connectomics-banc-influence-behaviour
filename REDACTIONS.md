# Redactions and changes

Every file in this repository is a byte-for-byte copy of the study's file, except those listed here. Nothing listed here changes a number, a line of working code or a scientific statement. `python3 tools/verify_release.py` checks every pinned file against the study's records and every edited file against this list.

## Files pinned by a freeze or seal record

The study's records pin 30 files. `freeze.json` pins the protocol, the extraction rules, the code and the run scripts. `outcomes/SEALED.sha256` and `outcomes/SEALED.json` pin the sealed outcome table and the records and scripts that built it. `results/pushed-sha256.txt` lists every file uploaded to the cloud machine for the primary run, and `results/s3_calibration/list-sha256.txt` pins the S3 list. 21 of them are released here byte for byte. The 400 per-draw profile files are pinned by `results/predictors/nulls_parquet_sha256.txt`. The 208 that were kept are byte-identical in the release attachment.

## Pinned files held back

None.

## Pinned files released as redacted copies

These pinned files held internal working names and words of the study's notes. They are released as copies in which only those words were replaced by neutral wording, the names of the working sessions by plain descriptions and the assistant's tool names by "web fetch" and "web search". No number, line of working code or scientific statement changed. Their bytes therefore differ from the digests in the study's records, and both digests are given here.

| File | What changed | Recorded SHA-256 (study's file) | SHA-256 of the released copy |
| --- | --- | --- | --- |
| `NOVELTY.md` | working words replaced by neutral wording (1) | `3170690b53f809546940a2d0674c42b5bf506558e3654233b898d0ecb84b7bc5` | `047d687a574800b9197d8781e50454563c07e5c1a9d0d6d74cc58774272a8217` |
| `PROTOCOL.md` | working words replaced by neutral wording (10); a language-model product name replaced (1); names of the working sessions replaced (1) | `da123da717b50c3bd5ee890be2543c0840a2092188ebe2d835e732c202c50e04` | `67f2d09e588f45fb84f9d4225b437b4dcf84e138ec8de9e6577798243be19b3d` |
| `code/analyse.py` | working words replaced by neutral wording (1) | `f301d3ce6eca902da2dbe24cf8de3574ba6fe034a751850dd25ef38fbcbafd0f` | `c0e0153ca6d3f4eb23cd75ff61686674f4390445d323b29a763e3ea00c88c40d` |
| `outcomes/EXTRACTION-LOG.md` | names of the working sessions replaced (1); working words replaced by neutral wording (39); a private folder name removed (1); a language-model product name replaced (2); the assistant's tool names replaced (27) | `23cedd08c473ee7e541988778552ef50e72914bf852eb82a2557954b305a95dd` | `0858f51b1b7ee5f0929d8252a4e767077d38d0fcc221227b134354f35f73a1c4` |
| `outcomes/EXTRACTION.md` | names of the working sessions replaced (1); working words replaced by neutral wording (3) | `eaa2f2d40bf6b24221709cdf6d1163a0805287e38d7e3a9895abcf19524d7be3` | `2b9fd0f366ff9776423338ddaafa2b17dfe64cc51e3790ed41f1d7cf6e373ac4` |
| `outcomes/SEALED.json` | working words replaced by neutral wording (1) | `71dfb10eeaf943fd3fda16002f138d9a8d9ea47646c421e3b80ef542be3fec3d` | `2769f7e68a9c6fdcfe842c78e8a443d0066268c490bad467ffb26f4ff24f9ab4` |
| `outcomes/build/records_agents.py` | working words replaced by neutral wording (2); the assistant's tool names replaced (1) | `d7c2fe449b0e19aa1b92e05c857ff24e84fdf38b41f925870b55dc8de7a0f915` | `a8b38c499f518d23fe15fd92a53124e95f2acccc292bed1a1bdaaee530e4a9c3` |
| `outcomes/build/seal.py` | working words replaced by neutral wording (1) | `b507c8cc82ddf23115c1a11d3e7fbcba009adda30fea23bcd7bf345f11437152` | `f43cb726e101639b91fca786c6072ea720a7eb758249c768f5273808c6a2de92` |
| `run/freeze.py` | working words replaced by neutral wording (1) | `1489fcf058d3300714b19742ce0f359496096311957d68bd86b9c7db0983a908` | `81a0bee5ab82cde93bb77d4ea86a971377f9345815076098a2a6cd060b757e3a` |

## Files edited for release

These files are not pinned by any record. Working words of the study's notes were replaced by neutral wording, names of the cloud machines and home paths on them were made general, a scratch path of the working session was shortened, and references to files outside the release are marked as such.

| File | What changed | SHA-256 of the study's file | SHA-256 of the released copy |
| --- | --- | --- | --- |
| `REPORT.md` | working words replaced by neutral wording (4) | `0ec4d132f6afbc0256b227493b0d45d6f49ad1d7c7eae9b942318c1db10770c0` | `06eef46bf4fda233591e9c112994a0f469bf4dee51cccdfbab6fbe3e347d3fa4` |
| `freeze.json` | working words replaced by neutral wording (1) | `03bebc96199081f69dc0e1f93f5b8a42ff440b2990919e4a38044d21a54c08c4` | `b74eb5eff14ab2223f06f9b45a45210b67cbb2f0288433c3d91c4c2f021e10c6` |
| `pilot/PILOT.md` | working words replaced by neutral wording (4); names of the cloud machines made general (2) | `1cbec6acdfd524c7c06d24df0e3d600f8add58bcb14ea4c9d2276b6fcc0d3031` | `ff74cb8fe7471f6212cb26bbf286e983e229f984f53799532d5fba928f5c1e5e` |
| `pilot/endtoend/README.md` | working words replaced by neutral wording (1); names of the cloud machines made general (1) | `1845f42fbfe85970faa86f13f8771c7cead50373e2eb8ea0e08f8209ff9bbe3a` | `93b392238f4ea36a7414acf2f2c714f06024f073c2ebacc38d0865cf7b5359e9` |
| `pilot/endtoend/results/env-versions.txt` | home path on the cloud machine made general (1) | `f08deaf660c205fcf1ea4564a9562b81ed0c90968d9bd1f17abee07102c915d6` | `d3e3ab718670232d334ed1d383a4bb58128d867bbe1c7c216ea5117c2bc96207` |
| `pilot/endtoend/results/predictors/run.json` | home path on the cloud machine made general (1) | `9f39a3158c63418a796f241c8ccaa839c36563033f4a08670f0ba9da7b2f138d` | `bc44bbe98e6a76eafab2cc71d3f350bfec632ce379ce752a7415aa3b24418b1f` |
| `pilot/endtoend/results/time_analyse-log.txt` | home path on the cloud machine made general (1) | `6ab3af35d177774ec45d9c6ab8d0cf81445f273b0cb6b149f954b3cecbd60ae5` | `6c801deb8cc71064da43b3495b97c6e3a60dc55b825c88f7ad480e4183e94c7a` |
| `pilot/endtoend/results/time_predictors-log.txt` | home path on the cloud machine made general (1) | `2deb558ce41e8a89b5f3fb35046333641a84cf87886865769192e6f95534af32` | `64e8e6db506f5fb89575c766e91ae71a09e997caa113083336b0fae1e83f6f9f` |
| `pilot/out/env-versions.txt` | home path on the cloud machine made general (1) | `3a4f2949bebefc69e9122f46f21b3be0aa6661270182035a99c0863d9f0545bf` | `de133c97d7911fc955c46054e91b8bcc3cc1f59272b4af242379927ec2085a56` |
| `pilot/out/time-log.txt` | home path on the cloud machine made general (2) | `b6b96596853b5ea50e92b7c5d1b39885a264f9e2ed94296642faccdf83ac1431` | `966f8167df13aa269fdc61b394172d3aaffa3c42948d94604b5178f43d69915b` |
| `pilot/out/time2-log.txt` | home path on the cloud machine made general (1) | `67cd0c71c52de7812509e01c8c8e6feb7a275f99da45576193652a1d94720d13` | `4b1dcb6fe90067bbb108b030fe303759c75a23367a27b7d9efdbcdb3bbd66bf8` |
| `pilot/pushed-sha256.txt` | scratch path of a working session shortened (9) | `a378273f492a3d6d7d169c8bc323cb0edc7f4666412ae9b20f4980ed49f731cb` | `05fea6cd64501e2e3419fde33567c425b7ed6530cb2e7da5758910ef995d566d` |
| `results/aws_costs.json` | working words replaced by neutral wording (1); mention of another study's machine removed (1); names of the cloud machines made general (3); spending on other projects removed (1) | `05a2b4aab9a3ca317130f7c56d17108d4bfc5e55ab931f6a5047a35a526626ad` | `eaf9ff5234ca311376bf110fd67e04c41db695f770c930a8b5b467e69138d7a5` |
| `results/env-versions.txt` | home path on the cloud machine made general (1) | `f08deaf660c205fcf1ea4564a9562b81ed0c90968d9bd1f17abee07102c915d6` | `d3e3ab718670232d334ed1d383a4bb58128d867bbe1c7c216ea5117c2bc96207` |
| `results/predictors/run.json` | home path on the cloud machine made general (1) | `517813656c4ad529880e8b7ac3cd90beda5f86a23dc87c9d21f68dc6347c639d` | `b8a8bdc427a4e8e1e1232ddd34808069d37a2b24bfc3c696ae0c68dc89d4d4c0` |
| `results/s3_calibration/SOURCE.md` | working words replaced by neutral wording (2) | `99d54883656496e5b803e32b6e375089b88e93e5fc08d09f424cdabf980edbeb` | `993419cabad4ebc64455bf6f09f6ae481b1cc56640152bf8a1bafa00757c0151` |
| `results/time_analyse-log.txt` | home path on the cloud machine made general (1) | `05d7652908da840cfd6f7a09440ab0284108b85993e0ecc15c386a08b4c99658` | `86c6ab61dcb51e7b92457f4dce518e6cbda53a06d9eda5a526711c390705ec4e` |
| `results/time_predictors-log.txt` | home path on the cloud machine made general (1) | `00749852f9866e5664c6f53aadabf92134de2a801045be1a913c840854c5222c` | `6d34e8a628b1234b5f5b61c7e645c10d7f4dd93087789a456d2c3d85238509b5` |
| `scripts/check_report.py` | working words replaced by neutral wording (1); reference to a file outside the release marked (2) | `aeb6ddf6f59e966ce53c764a4151d16d2fb11dcf8a5ee3c6e74d0bf6af6a0511` | `bd5eeb60a50889940066d4718971483efdd71b2abc8089e42455fa656fcaae8e` |

`freeze.json` is the freeze record itself and no record pins it. Only its note changed. Its 17 digests and its time stamp are unchanged.

## Files released under another name

Run outputs whose names ended in `.log` keep their content and end in `-log.txt` instead.

| Name in the study | Name here |
| --- | --- |
| `results/analyse.log` | `results/analyse-log.txt` |
| `results/fetch.log` | `results/fetch-log.txt` |
| `results/predictors.log` | `results/predictors-log.txt` |
| `results/s3_calibration/analyse.log` | `results/s3_calibration/analyse-log.txt` |
| `results/setup.log` | `results/setup-log.txt` |
| `results/time_analyse.log` | `results/time_analyse-log.txt` |
| `results/time_predictors.log` | `results/time_predictors-log.txt` |
| `pilot/endtoend/results/analyse.log` | `pilot/endtoend/results/analyse-log.txt` |
| `pilot/endtoend/results/fetch.log` | `pilot/endtoend/results/fetch-log.txt` |
| `pilot/endtoend/results/predictors.log` | `pilot/endtoend/results/predictors-log.txt` |
| `pilot/endtoend/results/rerun/analyse.log` | `pilot/endtoend/results/rerun/analyse-log.txt` |
| `pilot/endtoend/results/setup.log` | `pilot/endtoend/results/setup-log.txt` |
| `pilot/endtoend/results/time_analyse.log` | `pilot/endtoend/results/time_analyse-log.txt` |
| `pilot/endtoend/results/time_predictors.log` | `pilot/endtoend/results/time_predictors-log.txt` |
| `pilot/out/fetch.log` | `pilot/out/fetch-log.txt` |
| `pilot/out/pilot.log` | `pilot/out/pilot-log.txt` |
| `pilot/out/pilot2.log` | `pilot/out/pilot2-log.txt` |
| `pilot/out/run.log` | `pilot/out/run-log.txt` |
| `pilot/out/run2.log` | `pilot/out/run2-log.txt` |
| `pilot/out/setup.log` | `pilot/out/setup-log.txt` |
| `pilot/out/time.log` | `pilot/out/time-log.txt` |
| `pilot/out/time2.log` | `pilot/out/time2-log.txt` |
| `pilot/out/toy_test.log` | `pilot/out/toy_test-log.txt` |

## Post hoc files from the merged paper

The merged paper's Study 2 post hoc numbers and its Study 2 figure come from two scripts in the paper's folder, copies of the study's own `paper/posthoc_v2.py` and `paper/make_figures.py`. They are released in `posthoc/` with only their paths and docstrings set for this repository.

| File | Source | SHA-256 of the source | SHA-256 here |
| --- | --- | --- | --- |
| `posthoc/posthoc_study2.py` | merged paper folder, paper/posthoc_study2.py (paths and docstring adapted) | `72c0e316007f18fee7b399bf7bcb04a80fe3c8c6aa01f3121476384534f0b90b` | `bf39b5b8e81cee507cdeb857077fbb5a7cacf2e98f81d896fb3f0149fecffebf` |
| `posthoc/make_figures_study2.py` | merged paper folder, paper/make_figures_study2.py (paths and docstring adapted) | `c6a35d2cebb2ec5003026caa2b542fea37c9c59af6a940b54c3f71c0020d53aa` | `9b319c85ce0f99f7718c83113859a6284366a63dc6456805bbb3f789d0b698ca` |
| `posthoc/posthoc_study2.json` | merged paper folder, paper/posthoc_study2.json | `429fc044f9af3a513abde7f27836afd7a47762cde554b515241e4f66c7995b10` | `429fc044f9af3a513abde7f27836afd7a47762cde554b515241e4f66c7995b10` |
| `posthoc/figures/study2-class-scores.pdf` | merged paper folder, paper/figures/study2-class-scores.pdf | `7a1973a0189baa477d373fe8a3d45d5ab801f3a2c1174de8964257f9f488b8ec` | `7a1973a0189baa477d373fe8a3d45d5ab801f3a2c1174de8964257f9f488b8ec` |
| `posthoc/figures/study2-contrasts.pdf` | merged paper folder, paper/figures/study2-contrasts.pdf | `c3c62ef21bada2773e0a872e7486a76f49aca678263b8338fb865193ac3271f4` | `c3c62ef21bada2773e0a872e7486a76f49aca678263b8338fb865193ac3271f4` |

`posthoc/posthoc_study2.json` is byte-identical to the study's own `paper/posthoc_v2.json` (SHA-256 `429fc044f9af3a513abde7f27836afd7a47762cde554b515241e4f66c7995b10`).

## Written for the release

`README.md`, `LICENSE`, `CITATION.cff`, `HISTORY.md`, `.gitignore`, `data/README.md`, `data/MANIFEST.json`, the three scripts in `tools/`, this file and `SHA256SUMS`. `outcomes/SOURCES.md` is generated from the source table of the extraction log and the `source` column of `lines.csv`.

## Left out of the release

- **`STATUS.md`.** Internal working status of the study, with session names and machine names. `HISTORY.md` gives the dated sequence instead.
- **`notes/novelty-working-notes-2026-10-18.md`.** Working notes of the literature search behind `NOVELTY.md`, which is the record of that search.
- **`paper/`.** The study's own drafts of a single-study paper (versions 1 and 2), superseded by the merged paper. Its post hoc script and output are released in `posthoc/` in the merged paper's copy.
- **`results/predictors/nulls/*.parquet`.** The 208 per-draw profile files that were kept are a release attachment (`per-draw-profiles.tar.gz`), see the README.
