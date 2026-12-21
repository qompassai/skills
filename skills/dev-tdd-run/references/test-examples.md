# Good and bad tests — worked contrasts

Project-written examples for the anti-patterns in SKILL.md. The
mechanisms (behaviour-through-the-interface, independent expected
values) are upstream's, credited in `upstream-provenance.md`; the
examples here are re-derived, not copied.

## Behaviour, not implementation

```text
// GOOD: observable behaviour through the public interface
test "a confirmed order can be fetched back by its id":
    order = place_order(cart_with_one_item, valid_payment)
    fetched = get_order(order.id)
    assert fetched.status == "confirmed"

// BAD: coupled to an internal collaborator
test "place_order calls the payment module's charge function":
    spy = spy_on(payment_module)
    place_order(cart, valid_payment)
    assert spy.charge was called once with cart.total
```

The second test fails the day `place_order` is restructured, even if
every order still confirms. It tested the wiring, not the capability.

## Verify through the interface, not around it

```text
// BAD: reaches past the interface to a side channel
test "registering a user stores a row":
    register_user("Ada")
    row = database.query("select * from users where name = 'Ada'")
    assert row exists

// GOOD: the interface itself is the evidence
test "a registered user can be looked up by name":
    register_user("Ada")
    assert lookup_user("Ada").name == "Ada"
```

## Independent expected values (the tautology test)

```text
// BAD: the expectation is recomputed the way the code computes it,
// so the two can never disagree
test "invoice total sums the lines":
    lines = [line(10), line(5)]
    expected = sum over lines of line.price
    assert invoice_total(lines) == expected

// GOOD: the expectation is a known literal from the spec's example
test "invoice total sums the lines":
    assert invoice_total([line(10), line(5)]) == 15
```

Rule: if the test body contains the same algorithm as the code under
test, the test is decoration. The expected value must arrive from
somewhere the code does not control — a literal, a worked example in
the spec, a table from the standard the code implements.

## The adversarial counterpart

Every validation example above has a paired adversarial case the
50/50 split requires, for instance:

```text
test "checkout refuses an empty cart":
    assert checkout(empty_cart, valid_payment) is refused

test "invoice total rejects a negative-priced line":
    assert invoice_total([line(-1)]) raises a validation error
```
