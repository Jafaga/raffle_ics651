# Optional participant pilot — ready to run, data pending

No participant responses were collected or fabricated for the final report. The technical study is complete; perceived fairness remains future work. This protocol follows the manuscript's five draws per machine, rather than the midterm slide's separate 10-spin score challenge. Do not mix protocols in one dataset.

## Facilitator procedure

Invite 10–15 adult volunteers for an optional classroom activity without money or prizes. Explain that responses are anonymous, participation is voluntary, and they may skip questions or stop. Use P01, P02, etc.; do not collect names. Keep response files private and outside Git. Confirm any course requirements before treating this as formal research.

Start a fresh app session for each person. Alternate the first machine: odd IDs A first, even IDs B first. Both methods receive five spins. Ask participants not to open developer tools or discuss assignments with others. The server randomizes the method labels independently. A/B concealment is for a supervised classroom, not secure blinding: timing, reveal access, and server access can reveal the method.

Read aloud: “There are seven player outcomes and one No Winner outcome. Each has an intended probability of 12.5%. Repeated winners and No Winner are allowed. You will try two software methods with the same interface. Neither uses physical quantum hardware. Please judge your experience; neither method is supposed to be better.”

1. Complete five spins on each machine in the assigned order. Do not view bulk trials or reveal methods first.
2. Record the pre-reveal ratings below for A and B. Save the paper form or private CSV before revealing.
3. Click **Reveal the methods**, then read: “One method uses Python's pseudorandom number generator. The other runs a three-qubit Hadamard-and-measurement circuit in Qiskit Aer on a classical computer. Both target the same eight equal probabilities. Simulation does not produce physical quantum randomness.”
4. Record the post-reveal ratings using the same statements. Record A/B assignment from the screen and export the session JSON.
5. Start fresh for the next participant. Preserve pre-reveal answers unchanged.

## Participant form

Code: ______   Session ID: ______   First machine: A / B
Draws completed: A ___ B ___   Methods revealed only after initial ratings: Yes / No

Scale: 1 Strongly disagree, 2 Disagree, 3 Neither, 4 Agree, 5 Strongly agree.

| Statement | A before | B before | A after | B after |
|---|---|---|---|---|
| The results seemed random. | | | | |
| The process seemed fair. | | | | |
| Each player appeared to have an equal chance. | | | | |
| I would trust this system in a real drawing. | | | | |

Before reveal, which machine seemed more trustworthy? A / B / Same / Unsure

Does the No Winner rule seem fair? Yes / No / Unsure. Why? ______

What most influenced your initial ratings? ______

After the explanation, which machine seems more trustworthy? A / B / Same / Unsure

Did your opinion change after learning the methods? Why? ______

Facilitator only, after reveal: A method ______ B method ______

## Analysis plan

Record one row per person, phase, machine, and item in the blank response template. Keep raw ordinal ratings. Check duplicate IDs, incomplete forms, and early reveals. Report all exclusions and denominators. Analyze complete paired forms separately; do not invent missing ratings. Summarize count, median, range, and exploratory mean per item/method/phase. Report paired changes and preference counts. An exploratory paired Wilcoxon analysis requires handling ties and all-zero differences and correcting for multiple item tests. With a small convenience sample, prioritize descriptive patterns and quotes collected with permission. Do not infer causal label effects from before/after changes: order and explanation are confounded. No analysis is claimed until actual responses exist.
