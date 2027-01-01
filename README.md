# Asteroid precovery log

I am an amateur in Spain. I look for risk-listed asteroids (NASA/JPL Sentry) in public archival images from the Dark Energy Camera (DECam), using a Raspberry Pi and an AI assistant (Claude) that writes the code and runs the calculations.

This page records the rules of each search **before** I look at the images. For every plan I publish its SHA-256 fingerprint. If the plan is later changed, even by one character, the fingerprint no longer matches.

Nothing here is an official result. Measurements only count once the Minor Planet Center has reviewed them.

## Read this first: what the older entries do not prove

The plans below were frozen on my own computer on 27 and 28 December 2026, but I published their fingerprints here only afterwards, when I already knew the results. So this page **does not prove** that they came first. I list them for completeness.

From the next search on, the fingerprint goes up here before I look at any image.

## Fingerprints published after the fact

Times are local time in Spain (UTC+1).

| Written | Plan | SHA-256 |
|---|---|---|
| 27 Dec 2026, 22:16 | Stacking of 476 archival images | `163df7c62cc8dcc2854abd29afce25466bd96b0883dea92ee6cea8b0844b51ac` |
| 28 Dec 2026, 09:23 | Check of the 8 alerts from that search | `531eb60fa83340362b2eecba07e3021b768037f6f7927d0b81e6979a3430f66a` |
| 28 Dec 2026, 10:20 | Revised false-track test (failed its rehearsal, not used) | `8237eb0e7720598426072f363d8164d7350c4f5285c33777b471758845ca47f9` |
| 28 Dec 2026, 11:07 | Predicted position of 2016 GF1 in March 2016 | `13925de8649f2cf07807f54d91173bc3205fe4ac7177d9b619f49c933328ec6a` |
| 28 Dec 2026, 12:23 | Groups dropped by an earlier rule | `47409058a38e83e6171c381f3fe8d19d591b329ae8c949e2e9b2efb6ad03f542` |
| 28 Dec 2026, 19:02 | Search for long trails in 59 images | `ce5a0160f787cb403703020331a3b751680ef1733bf69db1d4e9339cb57587c2` |

## Fingerprints published before looking

Times are local time in Spain (UTC+1). The plan file, with its image list and rules, will be published after the search.

| Written | Plan | SHA-256 |
|---|---|---|
| 30 Dec 2026, 00:59 | Search for trails in 14 images taken before 11 July 2019 | `0dc30731a73b7c42cbd517f6b22ef60422e482b3d92ec743cc81c0978564219e` |
| 30 Dec 2026, 12:15 | Answer key for a blind check by a second person (8 images) | `a248325809931af4505319f1c8e18cf2d1307fb380644d635c3c84d59ab9d7e6` |
| 1 Jan 2027, 10:37 | Benchmark of the detection-check protocol: 500 negative and 25 positive cases | `ebaba3b940c1713660228041137920a7aa1174e364a780514cf97a557b3e7248` |
| 1 Jan 2027, 12:31 | Benchmark of the stacking protocol, v2 (supersedes v1; two errors found before running) | `93f7bde980e36d9a19c9012d40f955c119656208de882781f5f77f64b696d6ea` |
| 1 Jan 2027, 12:28 | Stacking program recovered from the original notebook | `506fa17094f31cde5771a798dd216ac0a32b7ea9cc1340d89baaddab592f843c` |
| 1 Jan 2027, 13:40 | Benchmark of the stacking protocol, v3 (voids the v2 result; 1,800 false tracks, pass mark fixed in advance) | `73a0db64a61735fb92b77f9b0ebb3a6239c303598ecf3b1abfa958c3ea872992` |
| 1 Jan 2027, 13:40 | Validation program for v3 | `8c9c1514f02d1d230cdc8e4813b86ea7b3f0e95154ed98c0b0508b553fa93495` |

## Results

**Result of v3 (1 Jan 2027): FAILED.** 8 false alarms in 1,800 false tracks (0.44 %, 95 % interval 0.23-0.87 %); the limit fixed in advance was 0.30 %. Loss of injected objects at S/N 10: 10.4 % (limit 15 %, met). All 8 came from groups of 3 or 4 images. Thresholds were not changed after seeing this. The v2 figure of 0.42 % is void. Results file SHA-256: `dbdd30ea66bfb677b53c294f90dccdb4b4fcd36c3b12893e0eaa1ee37e43e9d0`

## Data

- Images: NOIRLab Astro Data Archive (DECam).
- Orbits and risk list: NASA/JPL.
- Published observations: Minor Planet Center.
- Star positions: ESA Gaia DR3.

## Earlier work this builds on

Searching the DECam archive for risk-listed asteroids is not a new idea. The EURONEAR team did it for images up to July 2019: Vaduvescu et al. 2020, [arXiv:2009.00807](https://arxiv.org/abs/2009.00807).
