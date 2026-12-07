# Is This Raffle Fair? — ICS 651 final project

An educational comparison of a classical Python PRNG and a real three-qubit circuit executed in **Qiskit Aer software simulation**. It is **not a physical quantum random-number generator**. Seven players and No Winner each have an intended 1/8 probability.

## Start here

- [Final findings and full result tables](docs/FINAL_REPORT.md)
- [Demo and reproduction instructions](docs/DEMO.md)
- [Participant survey: ready, data pending](docs/SURVEY.md)
- [Primary results](results/summary.json), [extended experiments](results/extended/summary.json)
- [Actual local HTTP demonstration](results/network.json)

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

Open http://127.0.0.1:8000. Keep the server running during the demo. Use Python 3.10 or 3.11 for a new environment; the recorded archive used Python 3.9.6 with the pinned packages. The full historical environment is in `requirements-lock.txt`.

The previous https://is-this-raffle-fair.vercel.app is the static midterm prototype. This branch needs its Python server and has not been deployed there. The retained `vercel.json` is historical, not a deployment configuration for this backend.

## Final scope

The app preserves the existing green/blue interface, A/B tabs, single spin, saved-spin table, bulk trials and exports. The server now chooses the A/B assignment, executes the generators, saves records in local SQLite, and returns confirmed results. Reveal is explicit. Before reveal, exported method labels stay hidden; export again afterward to include the assignment. No participant responses are automatically collected.

The primary study records 10,000 draws per method. Extensions add ten 10,000-draw batches per method and 10,000 shots at each of three synthetic readout-error settings: **250,000 recorded research draws total**. The primary uniformity p-values are .938932 and .192322 (Holm-adjusted .938932 and .384643). Neither rejects the target model at .05. Do not interpret higher p-values as a fairness ranking.

## Reproduce and test

```sh
python experiment.py --out results/reproduced
python extended_experiment.py --out results/reproduced-extended
python -m pytest -q
npm test
# In another terminal, while server.py runs:
python network_demo.py --out results/network-new.json
```

`engine.py` is shared by API and experiment scripts. `random.js` retains the old browser generators for historical tests, but `app.js` does not call them. Primary CSVs include every observation, and summary files include hashes. Timing/network smoke tests are separate from fixed-seed statistical data.

## Boundaries

This is a classroom prototype, not a secure public raffle service. Python's Mersenne Twister is not cryptographically secure. The simulator also uses software sampling. Local SQLite records are persistent but not tamper-proof. Public hosting would need a production server, storage and access controls. No physical hardware, participant study, WAN benchmark, or second-device LAN test is claimed. No ICS 651 final rubric was available to verify course-specific compliance.

## Provenance

Based on [Jafaga/raffle_ics651](https://github.com/Jafaga/raffle_ics651), main `9311199`, plus preserved local app/index improvements. See the final report for differences between the midterm manuscript's descriptions and actual implementation. Original manuscript, Canva slides and synced references were not modified.
