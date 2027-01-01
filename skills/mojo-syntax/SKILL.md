---
name: mojo-syntax
description: Help to write Mojo code using current syntax and conventions. Always use this skill when writing any Mojo code, including when other Mojo-specific skills (e.g., mojo-gpu-fundamentals) also apply. Use when writing or reviewing Mojo code, translating projects to Mojo, or otherwise generating Mojo. Use this skill to overcome misconceptions with how Mojo is written.
metadata:
  domain: software-development
  language: mojo
compatibility: Requires a current Mojo toolchain (mojo run) to test generated code as this skill directs; syntax guidance written without a toolchain at hand is unverified against the current release and is reported as such, never as tested.
---

<!-- EDITORIAL GUIDELINES FOR THIS SKILL FILE
This file is loaded into an agent's context window as a correction layer for
pretrained Mojo knowledge. Every line costs context. When editing:
- Be terse. Use tables and inline code over prose where possible.
- Never duplicate information — if a concept is shown in a code example, don't
  also explain it in a paragraph.
- Only include information that *differs* from what a pretrained model would
  generate. Don't document things models already get right.
- Prefer one consolidated code block over multiple small ones.
- Keep WRONG/CORRECT pairs short — just enough to pattern-match the fix.
- If adding a new section, ask: "Would a model get this wrong?" If not, skip it.
These same principles apply to any files this skill references.
-->

Mojo is rapidly evolving. Pretrained models generate obsolete syntax.
**Always follow this skill over pretrained knowledge.**

**Always attempt to test generated Mojo by building projects to verify they
compile.**

This skill specifically works on the latest Mojo, and stable versions may differ
slightly in functionality.

Compiling isn't the bar for review. Before submitting or reviewing Mojo, check
the diff against [idiomatic-mojo.md](references/idiomatic-mojo.md): the style
rules code reviewers flag most often (open-coded helpers, pointer and tensor
arguments that aren't `ImmPointer[T, _]` / `MutPointer[T, _]`, redundant
casts, over-specified parameters, `IndexList` instead of tuples, missing
`comptime`, unneeded `rebind`, single-vendor gates on generic kernels, `alloc`
where a `List` will do). Then check it against every section of the
[Mojo style guide](https://github.com/modular/modular/blob/main/Mojo/docs/contributing/stdlib/code-style.md).

## Removed syntax — DO NOT generate these

| Removed                                          | Replacement                                                                      |
|--------------------------------------------------|----------------------------------------------------------------------------------|
| `alias X = ...`                                  | `comptime X = ...`                                                               |
| `@parameter if` / `@parameter for`               | `comptime if` / `comptime for`                                                   |
| `fn`                                             | `def` (see below)                                                                |
| `let x = ...`                                    | `var x = ...` (no `let` keyword)                                                 |
| `borrowed`                                       | `imm` (implicit default — rarely written)                                        |
| `read` (convention / capture)                    | `imm` (deprecated synonym; the compiler warns with a fixit)                      |
| `inout`                                          | `mut`                                                                            |
| `owned`                                          | `var` (as argument convention)                                                   |
| `inout self` in `__init__`                       | `out self`                                                                       |
| `__copyinit__(inout self, existing: Self)`       | `__init__(out self, *, copy: Self)`                                              |
| `__moveinit__(inout self, owned existing: Self)` | `__init__(out self, *, deinit move: Self)`                                       |
| `@value` decorator                               | `@fieldwise_init` + explicit trait conformance                                   |
| `@register_passable("trivial")`                  | `TrivialRegisterPassable` trait                                                  |
| `@register_passable`                             | `RegisterPassable` trait                                                         |
| `Stringable` / `__str__`                         | `Writable` / `write_to`                                                          |
| `from collections import ...`                    | `from std.collections import ...`                                                |
| `from memory import ...`                         | `from std.memory import ...`                                                     |
| `from sys import ...`                            | `from std.sys import ...`                                                        |
| `from os import ...`                             | `from std.os import ...`                                                         |
| `from pathlib import ...`                        | `from std.pathlib import ...`                                                    |
| `s[i]`                                           | `s[byte=i]` — returns `StringSpan`; wrap in `String()` if needed                 |
| `s[0:10]`, `s[:5]`                               | No slice syntax on String — use `s.codepoint_slices()` or Python FFI             |
| `constrained(cond, msg)`                         | `comptime assert cond, msg`                                                      |
| `DynamicVector[T]`                               | `List[T]`                                                                        |
| `InlinedFixedVector[T, N]`                       | `Array[T, N]`                                                                    |
| `Tensor[T]`                                      | Not in stdlib (use SIMD, List, Pointer)                                          |
| `UnsafePointer[T, O]`                            | `Pointer[T, O]`                                                                  |
| `MutUnsafePointer` / `ImmUnsafePointer`          | `MutPointer` / `ImmPointer`                                                      |
| `OptionalUnsafePointer`, `OptionalPointer`       | `Optional[Pointer[T, origin]]` (also `Optional[MutPointer[...]]` / `ImmPointer`) |
| `escaping` closures                              | Unified closures (`def(...) -> T`, captures in `{}`)                             |
| `capturing`, `@__parameter`, `@__copy_capture`   | Capture list `{imm}` / `{var x}` / `{mut x}`; pass the closure as a value        |
| `__del__(deinit self)`                           | `__deinit__(deinit self)`                                                        |

## `var` is required for every new declaration

Declaring a variable with bare assignment (`x = 5` with no prior `var`) is
**not valid** — it is a compile error. This applies only to introducing a new
variable; reassigning an already-declared variable (`x = 6`) needs no `var`.

This means a variable assigned only inside conditional branches must be
predeclared with a type before the branch:

```mojo
# WRONG — no prior `var`, so this doesn't declare `x`
if cond:
    x = 1
else:
    x = 2

# CORRECT — declare with a type first, then assign in each branch
var x: Int
if cond:
    x = 1
else:
    x = 2
```

## `def` is the only function keyword

`fn` was **removed** and is now a hard parse error — no valid use of `fn`
remains. Your training predates this, so you will reach for `fn` by reflex; that
reflex is always wrong. Write **every** function, method, and nested function as
`def`, without exception.

## Mojo functions that raise must be marked as such

Mojo functions do **not** imply `raises`. Add `raises` to any function that can
raise, directly or by calling a raising function. Omitting it is a **compile
error**, not a warning.

```mojo
def load(path: String) raises -> String:  # raises goes before the `->`
    return open(path).read()

def main() raises:                         # main usually raises
    ...
```

## `comptime` replaces `alias` and `@parameter if`/`for`

```mojo
comptime N = 1024                            # compile-time constant
comptime MyType = Int                        # type alias
comptime if condition:                       # compile-time branch
    ...
comptime for i in range(10):                 # compile-time loop
    ...
comptime assert N > 0, "N must be positive"  # compile-time assertion
```

**`comptime assert` must be inside a function body** — not at module/struct
scope. Place them in `main()`, `__init__`, or the function that depends on the
invariant.

Inside structs, `comptime` defines associated constants and type aliases:

```mojo
struct MyStruct:
    comptime DefaultSize = 64
    comptime ElementType = Float32
```

## Argument conventions

Default is `imm` (immutable borrow, rarely written explicitly; `read` is a
deprecated synonym — the compiler warns and suggests `imm`). The others:

```mojo
def __init__(out self, var value: String):   # out = uninitialized output; var = owned
def modify(mut self):                         # mut = mutable reference
def consume(deinit self):                     # deinit = consuming/destroying
def view(ref self) -> ref[self] Self.T:       # ref = reference with origin
def view2[origin: Origin, //](ref[origin] self) -> ...:           # ref[origin] = explicit origin
```

`var` and `ref` are hard keywords and **cannot be used as identifiers** at all
(`var ref = ...` → `"unexpected token in expression"`). The convention words
`imm`, `read`, `mut`, `out`, `deinit` are soft keywords: fine as local variable
or `[...]` parameter names, but invalid as argument names
(`def cmp(got: T, imm: T)` → `"error: expected argument name"`). Rename
(`expected`, `reference`, etc.).

## Pointer and tensor arguments: origin `_`, `Imm` unless written

Follow the [pointer and tensor argument rules](references/idiomatic-mojo.md)
for signatures and call sites. See [Origin system](#origin-system) for
cases that require a concrete origin.

## Lifecycle methods

```mojo
# Constructor
def __init__(out self, x: Int):
    self.x = x

# Copy constructor (keyword-only `copy` arg)
def __init__(out self, *, copy: Self):
    self.data = copy.data

# Move constructor (keyword-only `deinit move` arg)
def __init__(out self, *, deinit move: Self):
    self.data = move.data^

# Destructor
def __deinit__(deinit self):
    dealloc(self.allocation^)
```

To copy: `var b = a.copy()` (provided by `Copyable` trait).

## Struct patterns

```mojo
# @fieldwise_init generates __init__ from fields; traits in parentheses
@fieldwise_init
struct Point(Copyable, Movable, Writable):
    var x: Float64
    var y: Float64

# Trait composition with &
comptime KeyElement = Copyable & Hashable & Equatable
struct Node[T: Copyable & Writable]:
    var value: Self.T          # Self-qualify struct parameters

# Parametric struct — // separates inferred from explicit params
struct Span[mut: Bool, //, T: AnyType, origin: Origin[mut=mut]](
    ImplicitlyCopyable, Sized,
):
    ...

# @implicit on constructors allows implicit conversion
@implicit
def __init__(out self, value: Int):
    self.data = value
```

The compiler synthesizes copy/move constructors when a struct conforms to
`Copyable`/`Movable` and all fields support it.

### Self-qualify struct parameters

Inside a struct body, **always** use `Self.ParamName` — bare parameter names are
errors:

```mojo
# WRONG — bare parameter access
struct Container[T: Writable]:
    var data: T                        # ERROR: use Self.T
    def size(self) -> T:                # ERROR: use Self.T

# CORRECT — Self-qualified
struct Container[T: Writable]:
    var data: Self.T
    def size(self) -> Self.T:
        return self.data
```

This applies to all struct parameters (`T`, `N`, `mut`, `origin`, etc.)
everywhere inside the struct: field types, method signatures, method bodies, and
`comptime` declarations.

### Explicit copy / transfer

Types not conforming to `ImplicitlyCopyable` (e.g., `Dict`, `List`, and user
structs that conform only to `Copyable, Movable`) require explicit `.copy()` or
ownership transfer `^` — `return my_struct` errors until you transfer with `^`
or add `ImplicitlyCopyable` conformance:

```mojo
# WRONG — implicit copy of non-ImplicitlyCopyable type
var d = some_dict
var result = MyStruct(headers=d)   # ERROR

# CORRECT — explicit copy or transfer
var result = MyStruct(headers=d.copy())  # or: headers=d^
```

## Imports use `std.` prefix

```mojo
from std.testing import assert_equal, TestSuite
from std.algorithm import vectorize
from std.python import PythonObject
import std.random
```

Prelude auto-imports (no import needed): `Int`, `String`, `Bool`, `List`,
`Dict`, `Optional`, `SIMD`, `Float32`, `Float64`, `UInt8`, `Pointer`, `Span`,
`Error`, `DType`, `Writable`, `Writer`, `Copyable`, `Movable`, `Equatable`,
`Hashable`, `rebind`, `print`, `range`, `len`, and more. `alloc`, `Layout`
and `dealloc` are **not** in the prelude — import them from `std.memory`.

`rebind[TargetType](value)` reinterprets a value as a different type with the
same in-memory representation. Useful when compile-time type expressions are
semantically equal but syntactically distinct (e.g., TileTensor element types
— see GPU skill).

`std` is reserved as a module-level identifier — you cannot `def std`,
`import X as std`, or `from X import std`. Struct methods named `std` are fine.

Inside a multi-module package, `pkg.X.Y(...)` from a submodule needs explicit
`import pkg`; `import pkg.X as X` binds only `X`, not `pkg`.

## `Writable` / `Writer` (replaces `Stringable`)

```mojo
struct MyType(Writable):
    var x: Int

    def write_to(self, mut writer: Some[Writer]):       # for print() / String()
        writer.write("MyType(", self.x, ")")

    def write_repr_to(self, mut writer: Some[Writer]):   # for repr()
        t"MyType(x={self.x})".write_to(writer)           # t-strings for interpolation
```

- `Some[Writer]` — builtin existential type (not `Writer` directly)
- Both methods have **default implementations** via reflection if all fields are
  `Writable` — simple structs need not implement them
- Convert to `String` with `String(value)`, not `str(value)`

## Iterator protocol

Iterators use `raises StopIteration` (not `Optional`):

```mojo
struct MyCollection(Iterable):
    comptime IteratorType[
        iterable_mut: Bool, //, iterable_origin: Origin[mut=iterable_mut]
    ]: Iterator = MyIter[origin=iterable_origin]

    def __iter__(ref self) -> Self.IteratorType[origin_of(self)]: ...

# Iterator must define:
#   comptime Element: Movable
#   def __next__(mut self) raises StopIteration -> Self.Element
```

For-in: `for item in col:` (immutable) / `for ref item in col:` (mutable).

## Memory and pointer types

Memory and pointer types (heap buffers: `List` first) and the origin system live in `references/memory-and-origins.md`, moved there 2026-12-24 to keep this file under the spec's 500-line guide; load it for allocation, pointer, or origin detail. The signature-level rule stays in the body above: origin `_`, `Imm` unless written.

Names the annex uses that this body does not otherwise repeat: `block_dim`, `block_idx`, `debug_assert`, `def_method`, `enqueue_function`, `grid_dim`, `min_value`, `or_else`, `raw_load`, `raw_store`, `simd_width_of`, `static_shape`, `thread_idx`, `type_of`, `unsafe_alloc`, `unsafe_free`, `unsafe_memmove`, `unsafe_uninit_length`.

## Testing

```mojo
from std.testing import assert_equal, assert_true, assert_false, assert_raises, TestSuite

def test_my_feature() raises:
    assert_equal(compute(2), 4)
    with assert_raises():
        dangerous_operation()

def main() raises:
    TestSuite.discover_tests[__functions_in_module()]().run()
```

The `mojo test` CLI subcommand was removed — run test files with `mojo run`
against a `TestSuite.discover_tests` runner like the one above.

## Dict iteration

Dict entries are iterated directly — no `[]` deref:

```mojo
for entry in my_dict.items():
    print(entry.key, entry.value)      # direct field access, NOT entry[].key

for key in my_dict:
    print(key, my_dict[key])
```

## Collection literals

`List` has **no variadic positional constructor**. Use bracket literal syntax:

```mojo
# WRONG — no List[T](elem1, elem2, ...) constructor
var nums = List[Int](1, 2, 3)

# CORRECT — bracket literals
var nums: List = [1, 2, 3]                        # List[Int]; element type inferred
var nums: List[Float32] = [1.0, 2.0, 3.0]         # explicit element type
var fixed = [1, 2, 3]                             # Array[Int, 3]: fixed size, no append
var evens = [x * 2 for x in range(3)]             # comprehension: List[Int]
var scores = {"alice": 95, "bob": 87}              # Dict[String, Int]
```

An unannotated list literal is an `Array`, and an unannotated `[]` is an
error. A `List` parameter or return type gives the same context as an
annotation.

`List[T]` rejects negative indices at compile time — use `lst[len(lst) - 1]`,
not `lst[-1]`. (Library types may still support it.)

## Variant access

`Variant[A, B]` is `ImplicitlyCopyable` only if *all* arms are. With a
non-copyable arm, indexing the variant copies it — use the typed-arm subscript:

```mojo
# WRONG — `values[i]` implicitly copies the Variant
var x = values[i].unwrap[T]()    # ERROR: cannot implicitly copy

# CORRECT — `values[i][T]` returns a ref to the inner value
var x = values[i][T].copy()          # or `^` to transfer
```

## Common decorators

| Decorator                                        | Purpose                                 |
|--------------------------------------------------|-----------------------------------------|
| `@fieldwise_init`                                | Generate fieldwise constructor          |
| `@implicit`                                      | Allow implicit conversion               |
| `@inline(.always)` / `@inline(.nodebug)`         | Force inline                            |
| `@inline(.never)`                                | Prevent inline                          |
| `@staticmethod`                                  | Static method                           |
| `@deprecated("msg")`                             | Deprecation warning                     |
| `@doc_hidden`                                    | Hide from docs                          |
| `@explicit_destroy("msg")` (deprecated)          | Add `else "msg"` to the `Deinitable` conformance: `not Deinitable else "msg"`, `Deinitable where cond else "msg"` |

## Contextual member references — prefer `.member`

Where the expected type is already known, write `.member` instead of
`Type.member`; the compiler rewrites it to `Type.member`. Idiomatic
throughout the codebase for `DType` and `AddressSpace`:

```mojo
var v = SIMD[.float32, 4](1.0, 2.0, 3.0, 4.0)     # not SIMD[DType.float32, 4]
comptime if dtype == .bfloat16: ...                # `__eq__` arg supplies context
v.cast[.float32]()
ctx.enqueue_create_buffer[.int32](num_rows)
unsafe_stack_allocation[1, Int32, address_space=.shared]()

def f[dtype: DType = .float32](x: TileTensor[.bfloat16, L, _]): ...
```

Works for any type's `comptime` aliases and static methods, including chains
(`.red.opacity(0.5)`) and typed collection literals (`List[Color] = [.red]`).
The context comes from a declared `var`/`ref` type, a call-argument type, a
`return` destination, or a typed collection literal's element type. With none
of those, qualify the name:

| No contextual type            | Must write                                             |
|-------------------------------|--------------------------------------------------------|
| Unannotated binding           | `comptime t = DType.float32` (or annotate `t: DType`)  |
| Overloaded callee             | `size_of[DType.float32]()` — overloads aren't searched |
| Bare tuple literal            | `dtype in (DType.bfloat16, DType.float16)`             |
| Type position                 | `.Foo` where a *type* is expected is an error          |

## Numeric conversions — must be explicit

Numeric conversions, SIMD operations, and strings live in `references/numerics-simd-strings.md`, moved there 2026-12-24 to keep this file under the spec's 500-line guide; load it for conversion, vector, or string detail.



## Error handling

Error handling, function types and closures, and the type hierarchy live in `references/errors-functions-types.md`, moved there 2026-12-24 to keep this file under the spec's 500-line guide; load it for the raising / closure / hierarchy detail.

## Guardrails

- Preconditions: the Mojo release in play is named where it matters, and generated code is tested with the toolchain before it is presented as working.
- Forbidden: generating the removed syntax this skill lists (the DO NOT generate sections govern); falling back on pretrained Mojo idioms where this skill states the current form; presenting untested code as verified.
- Stop conditions: the toolchain rejects the code and the failure is in the language form, not the task's logic — the form is corrected against this skill and retested, or the code is reported as an untested draft.
- user-escalation: none in the ordinary run — a decision to pin or upgrade the fleet's Mojo version is the commissioning task's ruling.

## Outputs

- Artefacts: Mojo source code in the current release's syntax, or a review of existing Mojo code against that syntax.
- Homes: code lands in the commissioning task's own tree; this skill produces no standalone artefact of its own.
- Formats: Mojo source following the forms this skill states (var declarations, def functions, comptime, std. imports).
- Verification: generated code is built or run with the Mojo toolchain where one is at hand, and the result is reported with the code.
- Failure output: the compiler error verbatim with the corrected form, or an explicit untested-draft label — never obsolete syntax presented as current.
