# Bug report
Coin pickup double-collects: when two bodies enter the coin's area in
the same physics frame, `collected(value)` is emitted twice and the
coin count increases by 2× the coin's value. Single entries collect
correctly. Expected: exactly one emission and one count increase per
coin, whatever enters it.
