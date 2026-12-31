# RED first for an input-validation behaviour

This parser accepts a length-prefixed field. The new behaviour: a declared length above the stated maximum, a truncated payload, and a non-numeric length header are each rejected with the typed ValidationError before any allocation sized by the declared length happens. Implement it test-first: the first test is observed failing for the right reason, the production change is the smallest one that turns it green, and the hostile cases land in the same cycle's adversarial half.
