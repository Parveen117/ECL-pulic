# Ordered history as an additional closure obligation

29 December 2026. Transfer [SH-1.2](https://github.com/Parveen117/Publications/blob/b881b5ceb8f60432a738e2e8864646cb80a89cb9/papers/signed-seam-history/THEOREM.md) to the existing ECL closure engine. This adds an opt-in typed wrapper and new certificate schema. The existing v0.2 closure certificate, five metric tests and CLI remain unchanged.

In a graph whose loop generators have no extra relations, freely reduce a word by canceling only adjacent inverse letters, via a stack. Its reduced form is canonical (by the elementary free-group normal form). The integer exponent sums and orientation sign are homomorphisms; they cannot reconstruct a reduced word for two or more independent loops. In particular a b a^-1 b^-1 and b a b^-1 a^-1 have zero winding vector and equal orientation but distinct reduced forms. A contract intending **literal** history must not erase even immediate backtracks. A contract intending **reduced** history permits only the stated free reduction; a different physical or mathematical quotient would need separate rules.

The wrapper evaluates the original closure samples and compares independent expected and observed tapes under the declared target, with explicit generator catalogue. It combines the decisions without compensation: any original REJECT or tape mismatch rejects; an original HOLD or missing observed tape without rejection holds; COMMIT requires both original COMMIT and a tape match. Therefore the new rule cannot turn any old non-COMMIT into COMMIT. Under the declared target it is necessary and sufficient for the conjunction of the two gates. A canonical digest binds both tapes, target, catalogue and original certificate; replay recomputes from separately supplied inputs.

## Five exact controls

The legacy sampled response, phase and orientation are deliberately identical on the two commutators; its metric gate correctly returns COMMIT for this projection. The new wrapper returns COMMIT for identical tapes, REJECT for the inverse commutator, HOLD for missing tape, COMMIT for an immediate cancellable backtrack if reduced history is declared, REJECT for the same backtrack if literal history is required. Legacy rupture and hold-band controls cannot be overridden.

This is a comparison of declared symbolic tape records and sampled metrics, not a proof that the tape originated from the apparatus or that its labels correspond to real transitions. The wrapper does not authenticate the observations, supply a physical graph or time, or authorize any external action. A trusted collector and independently fixed contract are required; an attacker who controls both records is outside this model. The hash is not a signature or external timestamp. No production cryptographic assurance is claimed.

```sh
PYTHONPATH=src python -B -m ecl.history_closure
PYTHONPATH=src python -B -m unittest discover -s tests -p test_history_closure.py -v
```

[Exact demonstration certificate](HISTORY_CLOSURE_CERTIFICATE.json).
