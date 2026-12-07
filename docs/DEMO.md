# Class demo (about three minutes)

## Start the completed app

From the repository folder, use Python 3.10 or 3.11 for a fresh installation (the archived run used Python 3.9.6 and the exact lock file):

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

Open http://127.0.0.1:8000. The old Vercel URL is the earlier static prototype and does not run this Python backend. Do not present the old URL as the completed Qiskit implementation.

1. Explain seven players plus No Winner and the common 12.5% target.
2. Spin A, switch to B, spin B. The interface waits for a server response before showing the animation result.
3. Select **View my data**. Point out that a few spins naturally look uneven.
4. Run 10,000 trials per machine. These are new live demo draws, not the fixed-seed paper dataset. Keep those datasets separate.
5. Reveal the methods. Explain Qiskit is software simulation. Export trials CSV or session JSON.
6. Show the recorded experiment table and state that neither test rejects uniformity. A higher p-value is not a fairness ranking.

## Network demonstration

Open the browser developer tools Network panel, filter `/api/`, and spin. Show the JSON POST to `/api/draw` with session ID, machine, count and request ID. Show HTTP 200 and the response values. The client does not choose the winning method or seed. The server stores those with the results in SQLite before confirming.

With the server running:

```sh
python network_demo.py
```

This records real loopback HTTP measurements in `results/network.json`. Reusing the same request ID returns the stored result, rather than performing another raffle. A conflicting payload returns 409. These are a few local observations, not a latency benchmark or WAN test.

For an optional second-device demonstration on a trusted LAN, start `python server.py --host 0.0.0.0`, then visit `http://YOUR_COMPUTER_LAN_IP:8000` from a device on that network. Client isolation/firewall rules may prevent it. This has not been verified on a second device. The classroom server uses HTTP, has no login or rate limiting, and is not intended for public exposure. Use localhost for the verified demo.

## Reproduce the submitted experiments

```sh
python experiment.py --out results/reproduced
python extended_experiment.py --out results/reproduced-extended
python -m pytest -q
npm test
```

The primary CSV files should match the recorded SHA-256 hashes with the same package versions and backend configuration. Cross-version simulator output is not guaranteed identical. Do not regenerate repeatedly to search for preferred p-values. `requirements-lock.txt` records the full experiment environment.

## Troubleshooting

If spins report a server error, start `server.py` rather than a static file server. No browser randomness fallback exists. Retry the same draw/count after a connection failure to reuse its request ID within the current tab. Refresh clears client history, but the server database retains confirmed records. Keep exports before resetting. Stop the server with Control-C. If port 8000 is occupied, choose `--port 8001` and update the URL and network-demo `--base` argument.

## Presentation boundary

The backend, statistical runs, browser workflow and loopback API exchange were exercised. Physical quantum hardware, real participants, public deployment and a second-device network test were not completed. Use the pending-survey slide as future work, not participant results.
