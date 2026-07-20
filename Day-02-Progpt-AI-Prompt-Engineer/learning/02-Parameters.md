# Parameters

> Reference code:
```python
def display_response(name, answer):
    console.print(Panel(answer, title=f"Answer for {name}"))

class Student:
    def __init__(self, name, level="beginner"):
        self.name = name
        self.level = level
```

## 🤔 My Initial Thought

"Parameters are just the variable names inside the parentheses of a function. `name` and `answer` are parameters, and when I call the function I give them values. It's basically the same thing as an argument, just different wording people use loosely."

## ❌ Why My Thinking Was Wrong

"Parameter" and "argument" are NOT interchangeable, and the difference isn't pedantic — it maps to two completely different moments in time. A **parameter** is part of the function's *definition* — it's a placeholder that exists the moment you write `def`, before the function has ever been called. An **argument** is the *actual value* supplied at *call time*. Confusing these hides an important truth: parameters are contracts, arguments are the data fulfilling that contract. This distinction becomes critical once you deal with default values, keyword arguments, and `*args`/`**kwargs`, all of which are rules about the *contract*, not the specific call.

## 📖 What is it?

A parameter is a named slot in a function's signature that specifies what kind of input the function expects. When you call the function, you supply arguments that get bound to those parameter names inside the function's local scope.

```python
def __init__(self, name, level="beginner"):
```
Here `self`, `name`, and `level` are parameters. `level="beginner"` additionally makes `level` an **optional parameter with a default value** — if the caller doesn't supply one, `"beginner"` is used automatically.

## 🎯 Why Does It Exist?

Parameters exist to let a single function definition handle infinitely many different inputs without rewriting the function. `Student("Irfan")` and `Student("Maya", level="advanced")` both use the exact same `__init__` code, just with different data flowing through the same named slots. Without parameters, you'd need a separate, hand-written function for every possible student name and level — clearly unworkable.

## ⚙️ Internal Working

1. When Python compiles `def __init__(self, name, level="beginner"):`, it stores the parameter names *and* any default values on the function object itself (in `__defaults__`).
2. At call time — say, `Student("Irfan")` — Python performs **argument binding**: it walks through the given arguments in order and matches them to parameter names, positionally first (`"Irfan"` → `name`), then fills in anything unmatched using stored defaults (`level` → `"beginner"` from `__defaults__`).
3. These bindings become entries in the new stack frame's local namespace — literally `{'self': <Student obj>, 'name': 'Irfan', 'level': 'beginner'}`.
4. Default values are evaluated **once**, at function *definition* time, not at every call — this is why mutable defaults (like `level=[]`) are a classic Python trap: the same list object gets reused across every call that doesn't override it.

## 🧠 Mental Model

Think of parameters as labeled empty boxes on a shelf, created the moment you write the function. Calling the function is the act of putting specific items into those boxes. The boxes (names) are permanent and defined once; the items (values) change every time you call.

## 🌍 Real World Analogy

A parameter is like a blank field on a paper form — "Name: ______". The form (function) is designed once. Every person who fills it out (calls the function) writes something different into that blank, but the *label* of the field never changes.

## 🧩 Code Breakdown

```python
def __init__(self, name, level="beginner"):
```
- **`self`** — a parameter that will automatically receive the newly-created instance (Python passes it implicitly during `Student("Irfan")`).
- **`name`** — a required, positional parameter; the caller MUST supply this or Python raises `TypeError: missing required argument`.
- **`level="beginner"`** — an optional parameter with a **default value**; if omitted at call time, `level` inside the frame will be bound to the string `"beginner"`.
- **`=`** in this specific context is NOT assignment during a normal call — it's syntax that declares a default, evaluated once at `def` time.

```python
Student("Maya", level="advanced")
```
- **`"Maya"`** — a positional argument, matched to the first unfilled parameter (`name`, since `self` is handled automatically).
- **`level="advanced"`** — a **keyword argument**: explicitly naming which parameter this value goes to, regardless of position.

## Memory Diagram

**Function object `__init__`, stored once at class-definition time:**
```
__init__.__defaults__ = ("beginner",)   # only default values, matched from the right
```

**Calling `Student("Maya", level="advanced")` creates a new frame:**
```
Frame: __init__
  self  -> <Student object, id 0x099> (empty so far)
  name  -> "Maya"
  level -> "advanced"   # overrides the stored default
```

**Calling `Student("Irfan")` (no level given) creates a different frame:**
```
Frame: __init__
  self  -> <Student object, id 0x0A1>
  name  -> "Irfan"
  level -> "beginner"   # pulled from __defaults__, since caller didn't supply one
```

## Execution Flow

1. Python reads the class body, compiles `__init__`, and stores `("beginner",)` as its default tuple.
2. `Student("Irfan")` is called → Python allocates a new blank instance, then calls `__init__(new_instance, "Irfan")`.
3. Argument binding: `self` ← new_instance, `name` ← `"Irfan"` (positional), `level` ← not supplied, so pull `"beginner"` from defaults.
4. Frame executes, setting `self.name = name` and `self.level = level`, mutating the actual instance object (not just the frame).
5. Frame is destroyed; the fully-initialized instance is returned to the caller as the result of `Student(...)`.

## Common Beginner Mistakes

- Using a mutable object (like `[]` or `{}`) as a default value, not realizing it's shared across every call that doesn't override it.
- Assuming positional and keyword arguments can be freely reordered — positional arguments must come before keyword arguments in a call.
- Forgetting that `self` counts as the first parameter, leading to "missing 1 required positional argument" errors.

## My Mistakes

You're likely to conflate "parameter" and "argument" verbally (most people do), but more importantly you may assume default values are recalculated on every call — worth testing explicitly with a mutable default to see the shared-object trap firsthand.

## Key Takeaways

- Parameters are defined once; arguments are supplied per call.
- Default values are evaluated once, at definition time — dangerous with mutable defaults.
- Positional arguments bind by order; keyword arguments bind by explicit name.

## Interview Questions

**Easy**
- Q: What is the difference between a parameter and an argument?
  A: A parameter is the named placeholder declared in a function's signature at definition time (e.g. `name` in `def __init__(self, name):`). An argument is the actual value supplied at call time (e.g. `"Irfan"` in `Student("Irfan")`).

**Medium**
- Q: Why is `def f(items=[]):` considered a bug-prone pattern in Python?
  A: Default values are evaluated exactly once, at function-definition time, and that same object is reused on every call that doesn't override it. Since a list is mutable, if one call mutates it (e.g. `items.append(1)`), that change persists and is visible on every subsequent call that also relies on the default — producing hard-to-trace shared-state bugs.

**Hard**
- Q: How does Python decide which arguments are positional-only, keyword-only, or either, given `*` and `/` markers in a signature?
  A: Parameters before a bare `/` are positional-only (must be supplied by position, not by keyword name). Parameters after a bare `*` are keyword-only (must be supplied by name). Parameters between them (or in a signature with neither marker) can be supplied either way — by position or by explicit keyword.

**Expert**
- Q: Walk through exactly how `**kwargs` gets built into a dictionary during argument binding, including how key collisions with named parameters are resolved.
  A: During binding, Python first matches positional and explicitly-named parameters against the call's positional and keyword arguments. Any keyword argument passed at call time that doesn't match a declared parameter name is instead collected into a new dictionary, bound to the `**kwargs` parameter. If a keyword argument's name collides with an already-declared, explicitly-named parameter, Python raises a `TypeError` for "got multiple values" rather than silently letting it fall into `kwargs` — a name can only be bound once per call.
