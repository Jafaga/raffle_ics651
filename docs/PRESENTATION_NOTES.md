# Final presentation speaking guide

Suggested pacing: 10–12 minutes plus discussion. A final ICS 651 timing rubric was not available. For a shorter talk, skip the repeated-batch and network-timing tables while keeping their findings in the report.

1. **Is This Raffle Fair?** Last time I showed the prototype. For the final, I connected the proposed Qiskit circuit, moved drawing to a server, and recorded actual experiments. This uses simulation, not physical quantum hardware.
2. **What changed?** The same simple interface now receives confirmed server results. We have 250,000 recorded research observations, reproducible scripts and tests. The human study remains pending.
3. **Two questions.** Statistical fairness asks whether counts fit equal odds. Perceived fairness asks whether people trust the explanation. Completing one does not answer the other.
4. **Three qubits.** Start at zero, apply H to each qubit, then measure. Three independent qubits create eight equal-probability outcomes. 111 means No Winner and is never discarded. No entanglement is needed.
5. **Architecture.** Browser sends a request. Python generates outcomes and saves them in SQLite. Browser displays the confirmed response. Reusing a request ID returns the same result, avoiding an accidental extra drawing.
6. **Methodology.** Primary comparison: 10,000 draws per method, fixed seeds, expected count 1,250 each. Save every observation. Use chi-square with seven degrees of freedom and Holm-adjusted primary tests.
7. **Counts.** The table is actual output. The simulator's Player 4 count of 1,332 is the largest departure, 0.82 percentage points. Uneven samples are compatible with equal probabilities.
8. **Tests.** Raw p-values are .939 and .192; both adjusted values exceed .05. Neither test rejects uniformity. A larger p-value is not a fairness score. The test does not establish independence, security or equivalence.
9. **Repeats.** Ten additional batches per method retain every result. The aggregate p-values are .199 and .838. These checks make the report less dependent on one sample, but do not prove randomness.
10. **Bias.** Synthetic readout errors turn some ones into zeros. At 1%, 3% and 5%, the resulting samples depart from uniformity. This is a controlled simulation of bias, not measured hardware performance.
11. **Networks.** Actual localhost HTTP requests returned JSON and saved records. Replayed IDs returned identical values faster in this observation. These timings are illustrative and not a comparative benchmark. A second-device test remains unverified.
12. **Demo.** Open the running local app, spin A and B, view data, run bulk trials, reveal and export. Live draws differ from the archived experiment because their seeds are new. Do not use the old static Vercel page for this demonstration.
13. **People.** The survey and procedure are ready. No responses have been collected. Use five draws per machine, alternate first machine, record pre-reveal ratings and then ask again after an accurate explanation.
14. **Conclusion.** The implementation now executes the circuit and supports traceable experiments. Ideal counts fit the target model, and deliberately biased measurement shows why a technology label is insufficient. Claims about human trust and physical quantum randomness remain open.
15. **References.** Point to the repository, ordered records, package pins, Qiskit and SciPy documentation. All detailed caveats are in the final report.

## Likely questions

**Is the quantum method truly random?** This implementation is a classical software simulation. It models quantum probabilities but does not collect physical quantum entropy.

**Which method is fairer?** Neither test detected a departure from the common target. One sample being closer does not identify a fairer generator.

**Why not reroll No Winner?** Keeping 111 preserves all eight outcomes. Rerolling until someone wins changes the player probability to 1/7 and changes the question.

**Can it be used for a real public raffle?** It is a classroom prototype. Logs are persistent but not tamper-proof, and production access controls and deployment are outside the verified scope.

**Where are participant findings?** Data are pending. The final technical results are complete, and perceived fairness is explicitly future work.
