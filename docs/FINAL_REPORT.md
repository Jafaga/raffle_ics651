# Is This Raffle Fair? — Final findings

Justine Afaga, ICS 651. Prepared December 6, 2026 (Hawaiʻi time).

## Main finding

The implemented classical PRNG and ideal three-qubit Qiskit simulation produced samples consistent with eight equally likely outcomes. Neither primary chi-square test rejects uniformity at α = .05. This is evidence about the observed counts, not proof of randomness, independence, security, or a quantum advantage. The simulator runs on a classical computer and does not generate physical quantum entropy.

## What was completed

The final branch builds on GitHub `Jafaga/raffle_ics651`, fetched main commit `9311199`, while preserving the local app and index changes. The friendly green/blue application theme, A/B tabs, reel animation, single spin workflow, individual-spin history, bulk table and exports remain. New work adds Python's seeded Mersenne Twister PRNG, an executed three-qubit Qiskit Aer statevector circuit, a Flask JSON API, SQLite logs, server-side method assignment and an explicit reveal. The original browser generators remain in `random.js` only as historical/tested functions; the app no longer calls them.

The final scientific comparison changes the classical generator from browser Math.random to Python random.Random(seed). That makes it reproducible, but it is not cryptographically secure. Both experimental methods ultimately sample using software PRNGs. No quantum speedup is expected or claimed.

## Primary experiment: 10,000 draws per method

Fixed seeds were selected before inspecting the run: classical 65101 and simulator 65102. The circuit applies H to q0, q1 and q2, then measures into c0, c1 and c2. Qiskit displays bitstrings c2c1c0. Values 000–110 map to Players 1–7, and 111 maps to No Winner. No result is discarded. The exact statevector probability check verifies 1/8 for every basis state. There is no entanglement in this circuit.

| Bits | Outcome | Expected | Classical | Qiskit simulation |
|---|---|---:|---:|---:|
| 000 | Player 1 | 1,250 | 1,243 | 1,273 |
| 001 | Player 2 | 1,250 | 1,224 | 1,247 |
| 010 | Player 3 | 1,250 | 1,247 | 1,236 |
| 011 | Player 4 | 1,250 | 1,224 | 1,332 |
| 100 | Player 5 | 1,250 | 1,255 | 1,258 |
| 101 | Player 6 | 1,250 | 1,280 | 1,190 |
| 110 | Player 7 | 1,250 | 1,253 | 1,250 |
| 111 | No Winner | 1,250 | 1,274 | 1,214 |
| Total | All outcomes | 10,000 | 10,000 | 10,000 |

Each CSV contains all 10,000 ordered observations, with seed, trial, bits and outcome. Full precision test results and file SHA-256 hashes are in `results/summary.json`. The recorded environment is Python 3.9.6, Qiskit 2.2.3, Aer 0.17.2, NumPy 2.0.2 and SciPy 1.13.1. Python 3.9 is deprecated by this Qiskit version; use the pinned environment to reproduce this archive, or validate a newer Python environment separately.

## Statistical analysis

For each method, H₀ states that all eight outcome probabilities equal .125. Pearson χ² = Σ(O−E)²/E with E=1,250 and df=7. Expected counts comfortably exceed five. The test assumes independent categorical draws; frequency agreement itself does not verify independence. Two primary tests use α=.05 and Holm adjustment across those two tests.

| Measure | Classical | Qiskit simulation |
|---|---:|---:|
| χ² (7 df) | 2.3360 | 9.9344 |
| Raw p-value | .938932 | .192322 |
| Holm-adjusted p-value | .938932 | .384643 |
| Cohen's w | .015284 | .031519 |
| Largest deviation from 12.5% | 0.30 percentage points | 0.82 percentage points |

An exploratory 2×8 homogeneity test comparing the two distributions gives χ²(7)=9.91738, p=.193304, Cramér's V=.022268. It does not establish equivalence. The classical sample happened to lie closer to the target; that does not rank its generator as inherently fairer. We did not select seeds based on favorable p-values or run a full randomness certification suite.

## Manuscript extension: ten repeated batches

Ten additional 10,000-draw batches per method use seeds 65200–65209 and 65300–65309. All 200,000 draws and per-batch tests are recorded, including unfavorable results if present. These are separate from the primary experiment. Aggregate counts test 100,000 draws per method with expected count 12,500.

| Method | Aggregate uniformity p | Minimum single-cell batch count | Maximum single-cell batch count |
|---|---:|---:|---:|
| Classical | .199375 | 1,177 | 1,328 |
| Qiskit simulation | .838199 | 1,168 | 1,325 |

These summaries are descriptive robustness checks. Batch p-values are not additional independent claims that every batch is fair. Aggregate agreement still cannot certify the source of entropy.

## Synthetic readout sensitivity

The manuscript proposed asymmetric errors that turn a measured 1 into 0. Qiskit Aer executes those models at error probabilities 1%, 3% and 5%, with 10,000 logged shots each and fixed seeds 65401, 65403 and 65405. The confusion matrix is [[1,0],[r,1−r]]. These are deliberately synthetic models, not measured hardware calibration.

| 1→0 error probability | Uniformity p | Fit to specified biased model p |
|---|---:|---:|
| 1% | .007368 | .086385 |
| 3% | .000002249 | .227816 |
| 5% | 1.1604×10⁻¹³ | .269391 |

All three depart from uniformity at .05, including a Bonferroni threshold of .05/3. With three independent readouts, the model gives P(0)=(1+r)/2 and P(1)=(1−r)/2 for each bit. At 5%, the theoretical probability of 000 rises to 14.47% and 111 falls to 10.72%. The observed counts were 1,418 and 1,056. The effect illustrates why a quantum label alone cannot guarantee balanced outcomes. These runs do not measure a physical device.

In total, the research archive contains 250,000 actual software-generated observations: 20,000 primary, 200,000 repeated, and 30,000 synthetic-noise draws. Browser/network smoke-test draws are separate and are not mixed into the research dataset.

## Network and application verification

The browser exercised both machines, individual-spin statistics, 10,000-draw bulk requests, method reveal and a downloaded CSV. The CSV contained 20,000 draw rows. Python tests checked exact probabilities, fixed-seed reproducibility, invalid input, server-side assignment, database persistence, repeated requests and conflicts. Four original JavaScript tests also passed. Primary experiments were rerun to a separate directory and both CSV files matched byte for byte.

Actual loopback HTTP requests were recorded in `results/network.json`. In that run the simulator batch round trip took 12.508 ms and the classical batch took 4.155 ms. Identical retries took 1.676 and 1.359 ms. These few local measurements demonstrate a functioning protocol; they are not a controlled performance comparison. The server and client share one machine. No second-device LAN or wide-area experiment is claimed.

## Human study and limitations

Participant data remain pending. `docs/SURVEY.md` includes the facilitator script, consent language, five-draw-per-machine procedure, pre/post questions and analysis plan. An empty CSV template contains no fabricated responses. This follows the manuscript's five-draw protocol; the midterm slide's ten-spin scoring activity remains an alternative that should not be mixed into this dataset.

The server is single-process and uses a serialized generation lock and local SQLite. It has no accounts, rate limits, cryptographic commitments or tamper-proof audit log. A server operator can inspect assignments and change records. Timing or pressing reveal can break the informal blind. The browser no longer receives assignments before reveal, but this is not a secure double-blind study. HTTP is for localhost/trusted classroom use. Public hosting needs deployment work and operational hardening. The old static Vercel site is unchanged and does not execute this backend.

## Source reconciliation and rubric status

The actual seven-page Canva midterm explicitly says both modes use Math.random and Qiskit is a next step. The local Pages manuscript describes Web Crypto, survey storage and optional noise controls, which were not present in the inspected repository. This final report follows verified code rather than carrying those claims forward. Noise sensitivity is now implemented as a reproducible experiment script, not an extra participant-facing control. The source manuscript and original slides remain unchanged.

No ICS 651 final rubric was found in the project, connected Drive search, repository or relevant local file search. Available ICS 691G rubric/guideline files belong to a different course and were not applied. Therefore rubric-specific timing, submission format and grading compliance remain unverified.

## Sources and provenance

- Actual repository: https://github.com/Jafaga/raffle_ics651
- Midterm presentation: https://www.canva.com/d/5_0QqnMh9ts6SZ2
- Original abstract: https://docs.google.com/document/d/1Fyaoc4tXF2CfMUiq1zTpXxZeVRDeO2yrECnOTnrskx8/edit
- Local source manuscript: `~/Downloads/Afaga,Justine - Raffle Fairness Comparisons.pages` (read-only text extraction).
- Qiskit Aer simulator and shot memory: https://qiskit.github.io/qiskit-aer/tutorials/1_aersimulator.html
- SciPy Pearson chi-square test: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chisquare.html
- Research records: `results/*.csv`, `results/summary.json`, `results/extended/draws.csv`, `results/extended/summary.json`.
