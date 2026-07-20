# Classes

> Reference code:
```python
class Student:
    def __init__(self, name, level="beginner"):
        self.name = name
        self.level = level
        self.history = []

    def ask(self, client, question):
        ...
```

## 🤔 My Initial Thought

"A class is like a function that creates a variable with extra properties attached to it — `Student` is basically a fancy dictionary with `name`, `level`, and `history` fields."

## ❌ Why My Thinking Was Wrong

A dictionary just stores data. A class bundles **data together with the behavior that acts on that data**, and — critically — it's a *template* for creating many independent objects, not a single container. `Student` itself creates nothing; it's the blueprint. `Student("Irfan")` is what actually produces a real, independent object in memory. Thinking of a class as "a fancy dictionary" misses why `ask()` lives *inside* the class: it needs guaranteed access to that specific student's `name`, `level`, and `history` without you having to pass all three in manually every time.

## 📖 What is it?

A class is a blueprint that defines what attributes (data) and methods (behavior) its objects will have. It doesn't hold any specific student's data itself — it only describes the *shape* every `Student` object will follow once created.

## 🎯 Why Does It Exist?

Classes exist to bundle related data and behavior into a single reusable unit, and to let you create many independent instances of that unit without rewriting the logic each time. Without classes, tracking multiple students would mean juggling separate variables (`irfan_name`, `irfan_level`, `irfan_history`, `maya_name`, `maya_level`, `maya_history`...) and manually passing the right ones into every function call. Classes let each student "carry" their own data and the methods that operate on it, together, as one coherent object.

## ⚙️ Internal Working

1. When Python executes `class Student:`, it runs the entire class body once, creating a **class object** — stored in memory, containing the function objects `__init__` and `ask` as its methods.
2. This class object is bound to the name `Student` in the enclosing scope.
3. No student data exists yet — the class object is purely the blueprint (shared by every instance you'll ever create).
4. When you later call `Student("Irfan")`, Python: (a) allocates a brand-new, blank object in memory, (b) automatically calls `Student.__init__(new_object, "Irfan")`, which populates that specific object's attributes.
5. Methods like `ask` are stored *once* on the class object, not copied per instance — every `Student` object shares the exact same underlying `ask` function; only the *data* (`self.name`, `self.history`) differs per instance.

## 🧠 Mental Model

A class is an architectural blueprint for a house — the blueprint itself has no address, no furniture, no residents. Every time someone "builds" a house from that blueprint (`Student(...)`), an actual house appears at its own real address (its own spot in memory), with its own furniture (`self.name`, `self.history`) — but all houses built from the same blueprint have doors and rooms laid out identically (same methods).

## 🌍 Real World Analogy

A cookie cutter is the class. It doesn't contain any cookies. Every time you press it into dough, you get a new, separate cookie (an instance) — same shape (methods) as every other cookie from that cutter, but each one is a physically distinct piece of dough you can eat, break, or decorate independently.

## 🧩 Code Breakdown

```python
class Student:
```
- `class` — keyword telling Python to define a new blueprint/type, not a variable.
- `Student` — the name this class object will be bound to; by convention, capitalized.
- `:` — begins the indented class body, which will define attributes and methods shared by every instance.

```python
    def __init__(self, name, level="beginner"):
```
- `def` — this is a regular function definition, but placed inside a class body it becomes a **method**.
- `__init__` — a special method Python automatically calls right after creating a new blank instance; short for "initialize."
- `self` — refers to the specific instance being initialized (explained fully in `06-Self.md`).
- `name`, `level="beginner"` — parameters that will become that instance's specific data.

## Memory Diagram

**After `class Student:` executes (before any instance is created):**
```
Global namespace:
  Student -> <class object>
               .__init__ -> <function object>
               .ask      -> <function object>
```

**After `student = Student("Irfan")` executes:**
```
Global namespace:
  Student -> <class object>  (unchanged, still just the blueprint)
  student -> <Student instance, id 0x100>
               .name    -> "Irfan"
               .level   -> "beginner"
               .history -> []
```

Note: `.ask` is NOT copied onto the instance — Python looks it up on the class when needed.

## Execution Flow

1. Python reads and executes the `class Student:` block once at import/startup time, creating the class object and its methods.
2. Later, `Student("Irfan")` is called: Python allocates a blank instance, then calls `__init__(blank_instance, "Irfan")`.
3. `__init__` populates `self.name`, `self.level`, `self.history` on that specific blank instance.
4. The now-populated instance is returned and bound to the name `student`.
5. Any later call like `student.ask(client, question)` looks up `ask` on the class (since the instance itself doesn't store methods), and calls it with `self` automatically set to `student`.

## Common Beginner Mistakes

- Believing `class Student:` itself creates a student object (it only creates the blueprint).
- Forgetting that methods are shared across all instances, while attributes like `self.name` are per-instance.
- Defining a class attribute (outside `__init__`) expecting it to behave like a per-instance attribute, and being surprised when all instances share it.

## My Mistakes

Your earlier question, "why does `Student()` create an object?", suggests you're likely picturing the class itself as somehow "becoming" the object. In reality, `Student` and `student` (the instance) are two entirely separate objects in memory the whole time — the class never turns into or is consumed by an instance; it just gets *read* by Python to know how to build one.

## Key Takeaways

- A class is a blueprint; instances are the actual objects built from it.
- Methods live on the class and are shared; attributes set via `self.x = ...` live on the individual instance.
- `__init__` runs automatically right after a blank instance is created, to populate its starting data.

## Interview Questions

**Easy**
- Q: What is the difference between a class and an object (instance)?
  A: A class is the blueprint/definition; an object is a specific, independent thing built from that blueprint, with its own data in memory.

**Medium**
- Q: Where are a class's methods stored — on the class or on each instance?
  A: On the class itself. Every instance shares the exact same method objects; only the instance-specific data (set via `self.x = ...` in `__init__`) differs per object.

**Hard**
- Q: What happens if you define a mutable attribute directly in the class body (not inside `__init__`) — why is this risky?
  A: An attribute defined in the class body (e.g. `history = []` directly under `class Student:`) becomes a *class* attribute, shared by every instance, since it's created once when the class is defined. If one instance mutates it, all instances see the change, since they're all referencing the same underlying object — the fix is to create such attributes inside `__init__` using `self.x = ...` so each instance gets its own.

**Expert**
- Q: How does Python resolve `student.ask` when `ask` isn't found directly on the `student` instance?
  A: Python's attribute lookup first checks the instance's own `__dict__`. If not found there, it walks up the instance's class (and then that class's method resolution order, or MRO, across any parent classes) looking for the attribute. When found on the class as a function, Python wraps it into a "bound method," automatically supplying `self` as the instance, before returning it for calling.
