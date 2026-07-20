# Interview Questions — Full Set (All Topics)

All questions below are pulled together from files 01–11. Each includes its answer inline, organized by topic and difficulty, for quick review.

---

## Functions

**Easy**
- Q: What is the difference between defining a function and calling a function?
  A: Defining (`def`) creates a function object and binds it to a name without running the body; calling executes the body inside a fresh stack frame.
- Q: What happens if a function has no `return` statement?
  A: It implicitly returns `None`.

**Medium**
- Q: What is a stack frame, and what happens to it after a function finishes executing?
  A: A temporary block of memory holding one call's local variables and execution position; it's destroyed (popped off the call stack) once the function returns or errors.
- Q: Why can two different function calls use the same parameter name without interfering with each other?
  A: Each call gets its own isolated stack frame, so identical names in different frames point to entirely separate values.

**Hard**
- Q: How does Python's scoping (LEGB rule) affect what a function can "see" versus what it creates locally?
  A: LEGB (Local, Enclosing, Global, Built-in) is the order Python searches for names. Reading outer-scope names works freely; assigning inside a function creates a new local name by default unless declared `global`/`nonlocal`.
- Q: Why does modifying a mutable argument inside a function affect the caller, but reassigning it doesn't?
  A: Arguments are passed by reference to the object. Mutating the object changes the shared object both caller and function see; reassigning the local name just repoints the local variable, leaving the caller's reference untouched.

**Expert**
- Q: How would you implement a function-call stack in a language without built-in function support?
  A: Maintain an explicit stack of frame objects, each holding local bindings, a return address, and enclosing-scope references; calling pushes a frame and jumps to the function start, returning pops it and jumps back.
- Q: How do closures "remember" enclosing variables after that scope has returned?
  A: The variable is stored in a shared "cell" object referenced by the inner function's `__closure__`, so it survives independent of the enclosing frame's lifetime.

---

## Parameters

**Easy**
- Q: What is the difference between a parameter and an argument?
  A: A parameter is the placeholder name in the function's definition; an argument is the actual value supplied at call time.

**Medium**
- Q: Why is `def f(items=[]):` bug-prone?
  A: Default values are evaluated once at definition time and reused across calls; mutating a mutable default persists that mutation across future calls that also rely on it.

**Hard**
- Q: How do `*` and `/` in a signature affect positional-only vs keyword-only arguments?
  A: Parameters before `/` are positional-only; parameters after `*` are keyword-only; parameters between (or with neither marker) can be given either way.

**Expert**
- Q: How does `**kwargs` get built during argument binding, and how are name collisions handled?
  A: Unmatched keyword arguments are collected into a new dict bound to `**kwargs`; if a keyword name collides with an explicitly declared parameter, Python raises a `TypeError` rather than letting it fall into `kwargs`.

---

## Return

**Easy**
- Q: What does a function return with no explicit `return`?
  A: `None`.

**Medium**
- Q: What's the difference between `return` and `print`?
  A: `print` outputs text for a human and gives the program nothing usable back; `return` hands a value back to the calling code for further use.

**Hard**
- Q: Can a function return multiple values — how does it actually work?
  A: Python packs them into a single tuple; the caller unpacks that tuple into multiple names.

**Expert**
- Q: Does a `finally` block still run after `return`?
  A: Yes — `finally` always executes before control actually returns to the caller, and a `return` inside `finally` silently overrides the original return value.

---

## Classes

**Easy**
- Q: What's the difference between a class and an object?
  A: A class is the blueprint; an object is an independent instance built from it, with its own data in memory.

**Medium**
- Q: Where do a class's methods live — on the class or on each instance?
  A: On the class; every instance shares the same method objects, differing only in their own instance data.

**Hard**
- Q: Why is defining a mutable attribute directly in the class body risky?
  A: It becomes a shared class attribute created once, so all instances reference the same underlying object — mutating it through one instance affects every instance.

**Expert**
- Q: How does Python resolve `instance.method()` when it isn't found on the instance directly?
  A: It checks the instance's `__dict__` first, then walks the class's method resolution order (MRO); once found as a function on a class, it's wrapped into a bound method via the descriptor protocol before being returned.

---

## Objects

**Easy**
- Q: What are the three defining characteristics of a Python object?
  A: Identity (memory location), type (its class), and value/state (current attribute data).

**Medium**
- Q: If `b = a`, do `a` and `b` refer to the same object?
  A: Yes — assignment copies the reference, not the object; both names point at identical memory.

**Hard**
- Q: How do you check if two names refer to the exact same object vs merely equal-looking objects?
  A: Use `is` for identity comparison; use `==` for equality (customizable via `__eq__`).

**Expert**
- Q: Why doesn't Python's small-integer caching apply to custom class instances?
  A: Small-int/string caching is a safe optimization for common immutable values; user-defined instances are generally mutable and each constructor call is expected to produce a genuinely distinct object, so no such caching is applied.

---

## Self

**Easy**
- Q: Is `self` a reserved keyword?
  A: No — it's an ordinary parameter name used by near-universal convention, not enforced by the language.

**Medium**
- Q: What's the difference between `student.ask(...)` and `Student.ask(student, ...)`?
  A: They're equivalent — the former has Python auto-bind `student` as `self`; the latter does that manually by calling the unbound function directly off the class.

**Hard**
- Q: Why does calling a method via the class without supplying `self` raise a `TypeError`?
  A: Accessed via the class, the method is a plain function requiring all its declared parameters; omitting the instance leaves one required positional argument unfilled.

**Expert**
- Q: How is `self`-binding implemented internally?
  A: Functions implement the descriptor protocol (`__get__`); accessing a method through an instance triggers `__get__`, producing a bound method object that auto-prepends the instance as the first argument on every call.

---

## Mistral SDK

**Easy**
- Q: What does the SDK do behind the scenes on `client.chat.complete(...)`?
  A: Builds a JSON payload, sends it via authenticated HTTPS to Mistral's servers, waits for a reply, and parses the JSON into a Python object.

**Medium**
- Q: Why is `client.chat` a separate object rather than a direct method on `client`?
  A: It mirrors the API's own grouping of related capabilities (chat, embeddings, files, etc.), keeping the top-level client object organized.

**Hard**
- Q: What can cause `client.chat.complete(...)` to raise an exception, and how should that be handled?
  A: Invalid/expired keys, rate limits, network issues, or bad parameters; production code should catch specific exception types and apply retry-with-backoff for transient errors while failing clearly on non-retryable ones.

**Expert**
- Q: Why load the API key from an environment variable instead of hardcoding it?
  A: Hardcoded secrets can be permanently exposed via version-control history even after removal; environment variables cleanly separate config/secrets from code, letting identical code run safely across environments with different credentials.

---

## System vs User

**Easy**
- Q: What are the three standard message roles?
  A: `system`, `user`, and `assistant`.

**Medium**
- Q: Why does persona text in `user` instead of `system` cause inconsistent behavior?
  A: `system` is trained to act as a standing, persistent instruction; `user` content is treated as the specific one-off request, so instructions placed there are less reliably treated as an enduring rule.

**Hard**
- Q: What happens if the `system` message is omitted entirely?
  A: The model still answers, using the `user` message alone, but falls back to default, unguided behavior with no custom persona.

**Expert**
- Q: How does the model architecture actually differentiate system vs user content?
  A: Through instruction-tuning/RLHF-style training on examples with distinctly marked roles, where compliant, persona-consistent outputs were reinforced for system-tagged content — the model isn't reasoning about roles at inference time, it's pattern-matching learned associations from training.

---

## Response Object

**Easy**
- Q: Is `response` a plain string?
  A: No — it's a structured object containing generated text plus metadata like model name, usage, and finish reason.

**Medium**
- Q: Why is `response.choices` a list?
  A: Because the API supports generating multiple candidate completions per request, even when only one is actually requested.

**Hard**
- Q: What does `finish_reason` tell you, and why does it matter?
  A: It indicates why generation stopped (`"stop"` naturally, `"length"` if cut off); ignoring it risks silently using truncated or incomplete output.

**Expert**
- Q: How does the SDK convert raw JSON into dot-accessible Python objects?
  A: It defines classes (often via Pydantic) mirroring the API's schema, parses the JSON into Python primitives, then builds class instances from that data — enabling dot-notation access plus validation.

---

## Rich

**Easy**
- Q: What's the difference between `print(answer)` and `console.print(Panel(answer))`?
  A: `print` shows plain undecorated text; `console.print(Panel(...))` renders a styled, bordered box using Rich's layout engine and ANSI codes.

**Medium**
- Q: Why doesn't constructing a `Panel` object show anything immediately?
  A: `Panel(...)` only describes what should render; actual drawing happens when passed to `console.print(...)`.

**Hard**
- Q: Why might Rich output look garbled in some CI/log environments?
  A: Those environments capture raw text without interpreting ANSI escape codes, so the invisible control codes show up as literal garbled characters.

**Expert**
- Q: How does Rich decide panel width, and does it adapt to terminal resizing?
  A: `Console` queries the terminal's current width fresh on every `print()` call, so panels adapt correctly to resizing rather than being locked to a size detected once at construction.

---

## Prompt Engineering

**Easy**
- Q: Is prompt engineering just writing grammatically correct questions?
  A: No — it's deliberately structuring input (persona, constraints, role separation) to reliably steer output.

**Medium**
- Q: Why does persona framing work better in `system` than `user`?
  A: `system` is weighted by training as a standing instruction; `user` content is treated as the specific request, making persona placement there less consistently effective.

**Hard**
- Q: How would you reduce the chance of a tutor model answering above a student's level, beyond stating the level?
  A: Add explicit vocabulary/format constraints, or provide a short example (few-shot) of an ideal answer at that level, rather than relying on the model to infer everything from one word.

**Expert**
- Q: What's the tradeoff between one dynamically-interpolated system prompt versus several hardcoded prompts per level?
  A: The interpolated version is easier to maintain and scales automatically, but offers less fine-grained control per level; hardcoded prompts allow carefully tuned differences per audience at the cost of more code to maintain.
