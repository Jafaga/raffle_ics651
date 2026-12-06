# Verification record

Completed on December 6, 2026, Hawaiʻi time.

- 10 Python tests passed, including the exact eight statevector probabilities, deterministic seeds, input rejection, persistence after app restart, replay identity, request-ID conflicts and preventing source-file serving.
- Four original JavaScript tests passed. These cover historical browser generator functions and CSV formatting; they do not validate the new backend.
- Browser smoke test: A spin, B spin, switching tabs, individual-spin statistics, 10,000 bulk draws per machine, reveal and trial CSV download succeeded. Export checked: 20,000 rows and both method names after reveal.
- Primary experiments rerun into a separate folder; both CSV files matched byte for byte.
- Extended runs completed: 200,000 ideal repeated observations and 30,000 synthetic readout-error observations. All observations saved.
- Real local HTTP exchange and replay recorded in `results/network.json`.
- Source-code syntax and whitespace checks passed after cleanup.

These checks do not establish real-world security or formal random-number certification. The retained Python 3.9 environment emits a Qiskit deprecation warning; it completed all recorded tests. No participant results, hardware run, WAN test, remote-device test or production deployment was performed.

The app has a persistent local SQLite database. Browser smoke tests are not participants and are not included in the experiment CSVs. The database is intentionally ignored by Git. Participant forms, if collected later, must remain private.
