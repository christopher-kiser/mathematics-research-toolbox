# Mathematics research standard for AI agents

Apply this standard whenever directing, continuing, reviewing, or reporting a research track using this toolbox. It governs the workflow, not the truth of any claim. Use the current project ledger to get the live state; the examples below are not permanent research priorities.

## Before opening or continuing a branch

1. **Read the checkpoint.** Identify the exact open statement at the active scope, its assumptions and quantifiers, what is already proved, and which routes have failed. “Continue” means resume the current proof obligation, not restart the literature search or reopen a failed route. Reopen one only if new evidence invalidates its stop condition.
2. **Name the bridge.** Say what the next action could prove that is not already known, and exactly how that conclusion would advance the open statement. If the missing implication cannot be stated, treat the activity as exploration or standalone work, not as progress on the active target.
3. **Choose one bounded, decisive check.** Prefer an exact witness, counterexample, or lemma to additional examples. Record in advance what counts as passing, what would kill the route, and what limit ends an inconclusive pass. Cite the primary statement and check its assumptions before transferring it to another project.
4. **Keep tracks separate.** Maintain distinct statuses for movement on the active proof obligation, a publishable side result, and a rejected or parked route. Do not count a valid side result twice.
5. **Prove coverage before accumulating cases.** If a claim ranges over all indices or parameters, check whether you can label the infinite part uniformly, account for the boundary, and independently count the finite part. If a link is missing, name it before adding more examples. When the shape is different, separate the checked cases from the uncovered family, identify what must be controlled uniformly, and run a decisive test of that bridge before expanding the batch. See [Count the interior, label the exterior](methods/count-the-interior-label-the-exterior.md#transfer-the-coverage-question-not-the-proof).

6. **Distinguish importing a question from importing a proof.** Call a transfer **established at target scope** only after naming the actual target object and conclusion, proving the mapping or exact comparison, and checking its hypotheses, quantifiers, and cost or error bound at that scope. A proved toy example or theorem in the source domain is not a proved transfer. Use **conditional** if the target implication is valid but a named hypothesis remains open; use **diagnostic only** if the imported move merely suggests a test. If the method changes the quantity, prove that the new quantity implies the original conclusion; never assume preservation.

### Questions to ask before expanding work

Apply these whenever the respective trigger is present. Answer them in the existing checkpoint, not in a separate routine report. Do not wait for the user to ask.

- **After a failed check:** What exactly failed: the claim, the test, or its inputs? What is the smallest one-variable experiment that can distinguish them while keeping the acceptance rule fixed?
- **Before extending a partial result:** What theorem can we state and preserve now? Write its exact scope and evidence before carrying it into the next regime.
- **Before rerunning or reporting verification:** Which parts were generated, replayed, and bound to the intended proof inputs? Can one verified existing artifact and one deliberate mismatch test the weakest link? Reserve broader reruns for obligations a bounded check cannot settle.

See [Isolate a failed proof check](methods/isolate-a-failed-proof-check.md).

Use this checkpoint format in existing research notes, rather than creating a new log for every minor check:

```text
Active target and scope:
Unproved statement:
Next action and why it bears on that statement:
If importing a method: target bridge and status (established | conditional | diagnostic only):
Pass / fail / stop conditions:
Result: proved at stated scope | conditional | experimental | falsified | inconclusive
Decision: continue | park | standalone | close
Next obligation:
```

## After the check

- **Continue** only if it proves a needed step, eliminates a live obstruction, or produces specific new evidence that justifies a different bounded test. Count excluded routes as information, not as fractions of a conjecture solved.
- **Park** when the test fails, the bound is exhausted, an essential prerequisite is unavailable, or further work would only add more examples or reformulations. Name what would justify reopening it. If no viable route remains, report the blocker instead of inventing work.
- **Save as standalone** when it is useful on its own but does not advance the named proof obligation. Audit proof, novelty, and scope separately. Tests can verify a finite witness; they do not establish a general theorem or novelty.

Never treat a restricted family, a model, or a construction on a different object as a proof of the general target. Report the exact scope and remaining gap. Do not estimate percentages of a prize problem solved from counts of lemmas, tests, or covered directions.

## Worked applications

- **P vs. NP:** Preserve the four-to-five SAT threshold as a candidate paper. Explore another restricted family on the prize track only if there is a precise proposed bridge to the general question and a test of that bridge.
- **Hodge:** A correspondence on a cover is not the missing action on the K3. Before generating another family of covers, identify a candidate and an exact preservation or noncancellation test for the pushed-down action. If this cannot be tested or proved, park the route.
- **BSD:** Audit saturation and the regulator result as standalone arithmetic. On the selected rank-two family's analytic track, prioritize routes that can prove the second derivative at 1 is nonzero, for example by controlling the terms that could cancel the positive contribution. Do not count more saturation work as closing that gap.

Start with the [toolbox's admission standard](README.md#admission-standard-for-future-methods) before adding any proposed method.
