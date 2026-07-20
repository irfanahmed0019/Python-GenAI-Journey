# Self

> Reference code:
```python
class Student:
    def __init__(self, name, level="beginner"):
        self.name = name
        self.level = level
        self.history = []

    def ask(self, client, question):
        ...
        self.history.append((question, answer))
        return answer
```

## 🤔 My Initial Thought

"`self` is just a required keyword Python forces you to write as the first parameter of every method — kind of like boilerplate you have to add but don't need to understand."

## ❌ Why My Thinking Was Wrong

`self` is not a keyword at all — it's an ordinary parameter name (you could legally call it `this` or `me`, and it would still work identically; `self` is just an overwhelmingly strong convention). Treating it as "meaningless boilerplate" hides the fact that it's the *entire mechanism* by which a method knows which specific object's data to operate on. Without `self`, `self.history.append(...)` inside `ask()` would have no way of knowing whether to modify Irfan's history or Maya's history.

## 📖 What is it?

`self` is the parameter that automatically receives a reference to the specific instance a method was called on. When you write `student.ask(client, question)`, Python automatically supplies `student` as the value for `self` — you never pass it explicitly yourself.

## 🎯 Why Does It Exist?

Methods are defined once on the class and shared by every instance, but each instance needs its own separate data. `self` exists to bridge that gap — it's how a single, shared piece of code (`ask`'s function body) can act on *different* data depending on which object called it. Without some way to reference "the current instance," a method would have no way to distinguish `student.ask(...)` for Irfan from a hypothetical `another_student.ask(...)` for Maya.

## ⚙️ Internal Working

1. `ask` is stored on the `Student` class as a plain function object: `def ask(self, client, question): ...`.
2. When you write `student.ask(client, question)`, Python does NOT simply call the function with those two arguments. It first looks up `ask` on `student`'s class, finds the function object, and wraps it into a **bound method** — a special object that remembers `student` as the instance to auto-supply.
3. This bound method is then called with the remaining arguments (`client`, `question`); internally, it's equivalent to calling `Student.ask(student, client, question)`.
4. Inside the function body, `self` inside that stack frame is bound to `student` — so `self.history` resolves to `student`'s own `history` attribute, specifically.
5. This is why `student.ask(...)` and `another_student.ask(...)` run the exact same code but affect entirely different data — `self` is different in each call's frame.

## 🧠 Mental Model

Think of a method as a form letter template that says "Dear [self], your balance is [self.balance]." The template (the method code) is written once. Every time it's "mailed" to a specific person (`student.ask(...)`), Python fills in `[self]` with that specific person's own information before the letter is processed — the same template produces personalized results depending on who it's being sent to.

## 🌍 Real World Analogy

Imagine a single TV remote control design (the method) that's mass-produced, but every physical remote (each `self`) is paired to one specific TV. Pressing the power button on remote #1 doesn't affect TV #2, even though both remotes run identical internal instructions — the crucial difference is which TV that specific remote is bound to. `self` is that pairing.

## 🧩 Code Breakdown

```python
def ask(self, client, question):
```
- `def ask` — defines a function named `ask`, stored on the class.
- `self` — the first parameter; by convention (not by force) named `self`, automatically bound to whichever instance the method is called through.
- `client, question` — ordinary parameters, supplied explicitly by whoever calls the method.

```python
student.ask(client, question)
```
- `student` — the instance through which the method is accessed; this is what becomes `self` inside the call.
- `.ask` — attribute lookup: Python finds `ask` on `Student` (not on `student` directly), and binds it to `student`, producing a bound method.
- `(client, question)` — the explicit arguments you provide; Python has already silently supplied `self=student` before these.

```python
self.history.append((question, answer))
```
- `self` — resolves to whichever instance is currently executing this method (e.g. the `student` object).
- `.history` — attribute lookup on that specific instance, finding its own private list.
- `.append(...)` — a list method, mutating that instance's `history` list in place.

## Memory Diagram

```
Student class object:
  ask -> <plain function, expects self, client, question>

student instance @ 0x100:
  name: "Irfan", level: "beginner", history: []

another_student instance @ 0x200:
  name: "Maya", level: "advanced", history: []
```

**Calling `student.ask(client, "What is a for loop?")`:**
```
New stack frame for ask():
  self     -> 0x100    (the "student" object specifically)
  client   -> <Mistral client>
  question -> "What is a for loop?"
```
Inside this frame, `self.history` resolves to the list at `0x100`, leaving `0x200`'s history completely untouched.

## Execution Flow

1. Python evaluates `student.ask` — an attribute lookup that finds `ask` on the `Student` class and binds it into a method object tied to `student`.
2. This bound method is called with `(client, question)`.
3. A new stack frame is created; `self` is bound to `student`, `client` and `question` to the supplied arguments.
4. Every reference to `self.x` inside the function body resolves against `student`'s own `__dict__`, not any other instance's.
5. When the method returns, the frame is destroyed, but any mutation made to `self.history` persists on the actual `student` object, since lists are mutable and shared by reference.

## Common Beginner Mistakes

- Believing `self` is a Python keyword rather than just a strongly-conventional parameter name.
- Forgetting to include `self` as the first parameter in a method definition, causing a `TypeError` about too many/few arguments when called.
- Manually passing the instance as the first argument when calling a method (`Student.ask(student, client, question)` works, but `student.ask(student, client, question)` would wrongly double it up), out of confusion about what Python auto-supplies.

## My Mistakes

Your original question — "why is `self` special?" — suggests the natural next confusion is assuming `self` behaves differently from other parameters at the language level. It doesn't; it's ordinary. What's special is only the *automatic binding* Python performs when a method is accessed via an instance (`student.ask`) rather than via the class directly (`Student.ask`).

## Key Takeaways

- `self` is a normal parameter, not a reserved keyword; the name is convention, not requirement.
- Python auto-supplies `self` as the instance when you call a method through an instance (`student.ask(...)`).
- `self` is what allows one shared method body to operate on different instances' independent data.

## Interview Questions

**Easy**
- Q: Is `self` a reserved Python keyword?
  A: No. It's an ordinary parameter name that is universally used by convention; Python does not require this exact name to work.

**Medium**
- Q: What is the difference between calling `student.ask(client, question)` and `Student.ask(student, client, question)`?
  A: They are functionally equivalent. `student.ask(...)` triggers Python to automatically bind `student` as `self` behind the scenes. `Student.ask(student, client, question)` does the same thing manually and explicitly, by calling the unbound function directly off the class and supplying the instance as the first argument yourself.

**Hard**
- Q: Why does calling a method directly on the class without an instance (`Student.ask(client, question)`, omitting `self`) raise a `TypeError`?
  A: Accessed directly through the class, `ask` is just a plain function expecting three positional arguments (`self`, `client`, `question`). With no instance supplied, only two arguments are given for three required parameters, causing a "missing 1 required positional argument: 'question'" style error, since the arguments shift by one position.

**Expert**
- Q: How does Python implement the binding of `self` internally — what's actually happening when you access `student.ask`?
  A: Functions in Python implement the descriptor protocol (`__get__`). When you access `ask` through an instance (`student.ask`), Python's attribute lookup finds the plain function on the class, then calls its `__get__(student, Student)` method, which returns a new `bound method` object wrapping both the original function and the instance. This bound method object, when later called, automatically prepends the stored instance as the first argument before invoking the original function — which is exactly how `self` gets filled in without you passing it explicitly.
