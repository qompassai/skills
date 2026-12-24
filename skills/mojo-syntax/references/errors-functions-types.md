# Error handling, function types, type hierarchy (reference annex)

Moved verbatim from SKILL.md (2026-12-24, maintenance-suite SKILL_TOO_LONG cure). The sections below are the original text, unedited.
## Error handling

`raises` can specify a type. `try`/`except` works like Python:

```mojo
def might_fail() raises -> Int:          # raises Error (default)
    raise Error("something went wrong")

def parse(s: String) raises Int -> Int:  # raises specific type
    raise 42

try:
    var x = parse("bad")
except err:                               # err is Int
    print("error code:", err)
```

`match` / `comptime match` / `if case` / `while case` are stabilized — see
[idiomatic-mojo.md §10](references/idiomatic-mojo.md) for the pattern forms
and when to prefer them over `elif` chains.

Unwrap `Optional`/`OptionalReg` with a pattern, not `.value()` /
`.unsafe_value()`. [§10](references/idiomatic-mojo.md) says which form fits:

```mojo
# WRONG
if not opt:
    return -1
use(opt.value())
# CORRECT
guard case .some(x) = opt else:     # else must exit
    return -1
use(x)                                # x stays bound to the end of the block
if case .some(x) = opt:               # use it only if present
    use(x)
var n = opt.or_else(0)                # default
```

Async is spelled `__async def` and `__await` (bare `async`/`await` still
parse but warn that async is unstable); support is unfinished and its types
are private — do not write async Mojo yet.

## Function types and closures

A closure is a nested `def` or a one-expression `lambda`, with any capture
list in `{}` after the arg list. `escaping`, `capturing`, `@__parameter`, and
`@__copy_capture` are removed:

```mojo
comptime MyFn = def(Int) -> None                  # closure trait
def runner[F: def(Int) -> None](f: F): ...        # closures are values
def apply[f: def(Int) thin -> Int](): ...         # comptime fn: must be thin

def closure(i: Int) {mut count, imm ptr, var x}:  # captures: mut/imm/var
    count += ptr[i] + x^                          # `^` at use site, not in `{}`

vectorize[simd_width](size, closure)

var inc = lambda (x: Int): x + 1                  # body is one expression
filter(items, lambda x {lo}: x > lo)              # types come from `filter`
filter(items, lambda x {lo} -> Bool: x > lo)      # captures before `->`
apply[lambda x: x * 2]()                          # comptime: thin lambda
```

Leave out lambda types the call site already gives. A lambda passed where a
function type is expected (`def(...)` or `Some[def(...)]`) takes its missing
parameter, argument, and result types from that type:

- It declares as many parameters and arguments as the expected type, not
  counting auto-parameterized ones (`Param[_]`).
- A type you write must match the expected type exactly; no conversions.
- Untyped arguments can drop the parentheses (`lambda x, y: x + y`). A bare
  list can't hold types or effects: write `lambda (x) raises: ...`.

With no expected type (`var f = lambda ...`), type every argument. The result
type is the body's rvalue type, so a body that returns a non-copyable argument
needs `.copy()`. A lambda body doesn't infer the caller's struct parameters:
`List(length=n, fill_with=lambda i: Float32(i))` fails, so write
`List[Float32](...)`.

`imm` is default. `var x` is owned — transfer with `x^` at the use site.
A closure with captures is a runtime value, so pass it as an argument
(`f(my_closure)`). Only a `thin` function or lambda can be a compile-time
parameter: no captures, and no capture list other than `{}`. A written `{imm}`
or `{mut}` makes a lambda capturing even when it uses no outer variable.

## Type hierarchy

```text
AnyType
  Deinitable                      — auto __deinit__; most types
  Movable                         — __init__(out self, *, deinit move: Self)
    Copyable                      — __init__(out self, *, copy: Self)
      ImplicitlyCopyable(Copyable, take)
    RegisterPassable(Movable)
      TrivialRegisterPassable(ImplicitlyCopyable, take, Movable, RegisterPassable)
```
