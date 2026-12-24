# Memory, pointer types, and the origin system (reference annex)

Moved verbatim from SKILL.md (2026-12-24, maintenance-suite SKILL_TOO_LONG cure). The sections below are the original text, unedited.
## Memory and pointer types

| Type                                    | Use                                                      |
|-----------------------------------------|----------------------------------------------------------|
| `Pointer[T, mut=M, origin=O]`           | Safe, non-nullable. Deref with `p[]`.                    |
| `MutPointer[T, O]` / `ImmPointer[T, O]` | `Pointer` with `mut` fixed. Write these in signatures.   |
| `Optional[Pointer[T, O]]`               | Nullable pointer; `None` is the null niche.              |
| `Allocation[T]`                         | Owning handle returned by `alloc`. Explicitly destroyed. |
| `Span(list)`                            | Non-owning contiguous view.                              |
| `OwnedPointer[T]`                       | Unique ownership (like Rust `Box`).                      |
| `ArcPointer[T]`                         | Reference-counted shared ownership.                      |

`UnsafePointer` and the other legacy pointer aliases were **removed** and are
hard errors (see the table at the top). Most of the pointer API was renamed
alongside them; those old spellings still compile but warn:

| Deprecated                | Replacement                             |
|---------------------------|-----------------------------------------|
| `alloc[T](n)`             | `alloc(Layout[T](length=n))`             |
| `p.free()`                | `dealloc(allocation^)`                  |
| `p[i]`                    | `p.unsafe_offset(i)[]`                  |
| `p + i`                   | `p.unsafe_offset(i)`                    |
| `p += i`                  | `p = p.unsafe_offset(i)`                |
| `p.load()` / `p.store(v)` | `p.unsafe_load()` / `p.unsafe_store(v)` |
| `p.init_pointee_move(v)`  | `p.unsafe_write(v)`                     |
| `p.init_pointee_copy(v)`  | `p.unsafe_write(copy=v)`                |

### Heap buffers: `List` first

A buffer that one function owns is a `List`, not `alloc` + `dealloc`. Never
write `unsafe_alloc` / `unsafe_free` in new code; they are being removed.

| Need                                              | Use                                                       |
|---------------------------------------------------|-----------------------------------------------------------|
| A buffer one function owns (test, bench, scratch) | `List(length=n, fill=v)` or `List(length=n, fill_with=f)` |
| A small fixed size                                | `Array[T, N](fill=v)`                                     |
| The host side of a device copy                    | `ctx.enqueue_create_host_buffer[dt](n)`, or a `List`      |
| Stricter alignment than `T`'s own                 | `alloc` with an aligned `Layout`, then `into_managed()`   |
| A type that owns heap storage                     | An `Allocation` field (below)                             |

```mojo
from std.memory import Layout, alloc

var x = List[Float32](length=n, fill_with=lambda i: Float32(i))
f(x)                     # an API that takes a Span
g(x.unsafe_ptr(), n)     # an API that needs a pointer
ctx.enqueue_copy(dev_buf, x)
ctx.synchronize()
# This list's last use is an async copy; keep it alive past the sync.
_ = x^

# Aligned: a live `Allocation` can't cross a call that raises, so finish
# initializing and call `into_managed()` before the next raising call.
var a = alloc(Layout[Float32, alignment=.of_bytes[64]()](length=n))
# SAFETY: The storage is fresh from `alloc`, so no element holds a value to
# leak.
_ = a.storage().unsafe_init_with(lambda _i: 0)
var buf = a^.into_managed()  # frees itself after its last use, even on raise
```

Mojo destroys a list after its last use, not at the end of its scope. Keep it
alive (`_ = x^`, with a comment saying why) past the sync or launch when an
async copy reads it after its last use, or when its address escapes untracked
(`Int(ptr)`, an untracked-origin field or cast). `ManagedAllocation` is not
re-exported by `std.memory`; import it from `std.memory.alloc`.

When you do need `alloc`, `alloc(Layout[T](length=n))` returns an
`Allocation[T]`, a linear type the compiler forces you to dispose of on every
path — pass it to `dealloc`, or call `unsafe_leak()` to take ownership of the
bare pointer:

```mojo
from std.memory import Layout, alloc, dealloc

var allocation = alloc(Layout[Int32](length=4))
var ptr = allocation.unsafe_ptr()
ptr.unsafe_write(Int32(1))
ptr.unsafe_offset(1).unsafe_write(Int32(2))
dealloc(allocation^)
```

A struct that owns heap storage should hold the `Allocation`, not a leaked
pointer. The compiler then enforces disposal on every path, and `dealloc`
gets the `Layout` it needs:

```mojo
from std.memory import Layout, Allocation, alloc, dealloc

struct Buffer[T: AnyType]:
    var _alloc: Allocation[Self.T]

    def __init__(out self, size: Int):
        self._alloc = alloc(Layout[Self.T](length=size))

    def __deinit__(deinit self):
        dealloc(self._alloc^)
```

Get at the storage with `self._alloc.unsafe_ptr()`, whose origin is tied to the
allocation. Don't substitute `Pointer.unsafe_free()`: it bypasses the `Layout`,
and for zero-sized `T` it frees the dangling sentinel that `alloc` returns.

A container that already tracks its own capacity may instead store a
`ThinAllocation` and supply the `Layout` again at `dealloc` time. That is
what `List` does; it is an optimization, not the default shape.

`Pointer` is **non-null by design** — `Bool(p)` is unavailable, not merely
deprecated. For nullable storage, use `Optional[Pointer[T, origin]]` (same
layout; `None` is the null niche). An `_` origin nested inside it, as in
`Optional[MutPointer[T, _]]`, makes the function generic over the origin.

## Origin system (not "lifetime")

Mojo tracks reference provenance with **origins**, not "lifetimes":

```mojo
struct Span[mut: Bool, //, T: AnyType, origin: Origin[mut=mut]]: ...
```

Key types: `Origin`, `MutOrigin`, `ImmOrigin`, `MutUntrackedOrigin`,
`ImmUntrackedOrigin`, `ImmStaticOrigin`. Use `origin_of(value)` to get a
value's origin.

**Never write `AnyOrigin` or `UnsafeAnyOrigin`** in any spelling
(`MutAnyOrigin`, `ImmAnyOrigin`, `MutUnsafeAnyOrigin`, ...) unless an API's
function type demands it, and never call `.as_unsafe_any_origin()`. They are
an unsafe escape the authoring machine slated for removal: they turn off exclusivity checking
and keep every value in scope alive. Function arguments take `_` (see Pointer
and tensor arguments). Where `_` can't be used, name a concrete origin, the
`Imm` form for data that is only read:

| Case                                              | Origin                                                                          |
|---------------------------------------------------|---------------------------------------------------------------------------------|
| GPU kernel passed to `enqueue_function` (no `_`)  | `MutUntrackedOrigin` outputs, `ImmUntrackedOrigin` inputs; helpers take `_`     |
| Nested pointer (`_` inside `_` is rejected)       | Inferred param: `def f[o: ImmOrigin](p: ImmPointer[ImmPointer[T, o], _])`       |
| Struct field borrowing a Mojo value               | An `origin` struct parameter                                                    |
| Non-owning struct field into heap/device/C memory | `MutUntrackedOrigin` / `ImmUntrackedOrigin`                                     |
| A function type an API fixes                      | The API's type exactly, e.g. `def_method`'s `Pointer[Self, MutUnsafeAnyOrigin]` |

Replacing AnyOrigin can expose a latent lifetime bug: wrong results, usually
no crash. A live any-origin value keeps every value in scope alive, so code
that hides a pointer to `x` from the checker (stored in an any- or
untracked-origin field, laundered through `unsafe_from_address=Int(...)`, or
cast with `.as_unsafe_any_origin()`) only worked by accident. Once origins are
threaded through, `x` is destroyed after its last *visible* use. Confirm with
`_ = x` after the real last use; fix by tying the pointer (origin parameter on
the struct, `Pointer(to=x)` with no cast), never by restoring AnyOrigin or
switching to an untracked origin. Origins don't reorder loads or stores, so
don't blame aliasing. The one codegen effect is mutability: on GPU, loads
through an `ImmPointer` or immutable `TileTensor` are invariant by default, so
don't read memory other threads rewrite through one.

