# Objects

> Reference code:
```python
student = Student("Irfan", level="beginner")
```

## 🤔 My Initial Thought

"An object is just the variable `student` — it IS the data `{"name": "Irfan", "level": "beginner"}`, similar to a dictionary."

## ❌ Why My Thinking Was Wrong

The variable `student` is not the object — it's a **name that points to** the object. The object itself is a distinct thing living somewhere in memory, with an identity, a type, and data. `student` is just a label you can attach or remove from that object. This distinction matters the moment you write `another_ref = student` — you now have two names pointing at the *same* object, not two separate objects. If objects were "just the variable," that sharing behavior would make no sense.

## 📖 What is it?

An object is a concrete instance of a class, living in memory, with three defining characteristics: **identity** (a unique location in memory, viewable via `id()`), **type** (which class it was built from, e.g. `Student`), and **value/state** (its current attribute data, like `name` and `history`).

## 🎯 Why Does It Exist?

Objects exist so that data and the operations on that data can be grouped, tracked, and passed around as a single unit, independent of what name currently refers to it. `client.chat.complete(...)` returns an object (a `ChatCompletionResponse`) rather than loose separate variables, so all its related data — the model used, the generated text, token counts — travels together and can be handed to any function without losing structure.

## ⚙️ Internal Working

1. `Student("Irfan", level="beginner")` triggers Python to allocate a new region of memory to hold this object's data.
2. Python assigns it a unique identity (its memory address, exposed via `id()`).
3. The object internally stores a reference to its type (`Student`), so Python always knows which class's methods to use when you call `student.ask(...)`.
4. The object also holds its own `__dict__` — essentially a private dictionary mapping attribute names (`"name"`, `"level"`, `"history"`) to their current values for *this instance specifically*.
5. `student = Student(...)` then binds the name `student` in the current scope to point at this object's memory address — it does not copy the object into the variable.

## 🧠 Mental Model

Think of an object as a physical box sitting in a warehouse (memory), with a label on the outside saying what kind of box it is (its type) and a contents list inside (its attributes). A variable name is just a sticky note that says "this box" — you can move the sticky note, put a second sticky note on the same box, or throw the sticky note away, but none of that changes the box itself.

## 🌍 Real World Analogy

Your phone contact "Mom" doesn't contain your actual mother — it's a pointer to a real person who exists independently. If you rename the contact to "Mother" or delete the contact entirely, your actual mother is completely unaffected. Similarly, `student` doesn't contain the `Student` object — it's a reference to one that exists on its own.

## 🧩 Code Breakdown

```python
student = Student("Irfan", level="beginner")
```
- `student` — a name being created in the current scope (not the object itself).
- `=` — binds the name on the left to whatever the right-hand side evaluates to.
- `Student(...)` — a call expression that triggers object creation: Python allocates memory, sets the object's type to `Student`, runs `__init__` to populate it, and produces a reference to the finished object as the result of this expression.
- `"Irfan"` — the positional argument bound to the `name` parameter inside `__init__`.
- `level="beginner"` — a keyword argument, explicitly overriding (or in this case matching) the default value for `level`.

## Memory Diagram

```
Heap (object storage):
  Object @ 0x100:
    type: Student
    __dict__: { "name": "Irfan", "level": "beginner", "history": [] }

Global namespace (name bindings):
  student -> 0x100
```

If you later ran `mentor = student`, the diagram would become:
```
Global namespace:
  student -> 0x100
  mentor  -> 0x100      # same object, two names
```

## Execution Flow

1. Python evaluates `Student("Irfan", level="beginner")` first, since assignment evaluates the right side before binding the left.
2. This triggers object allocation, type-tagging, and `__init__` execution, ultimately producing a reference to a fully-formed object.
3. `student = ...` binds the name `student` to that reference in the current scope.
4. Any later use of `student.name`, `student.ask(...)`, etc. first resolves `student` to the object's memory location, then looks up the requested attribute or method on that object (or its class).

## Common Beginner Mistakes

- Believing `another = student` creates a second, independent copy of the object (it creates a second name pointing at the same one).
- Confusing an object's *type* with its *value* — two `Student` objects have the same type but different, independent data.
- Assuming all objects are mutable "boxes" — some object types (like strings, tuples, ints) are immutable, meaning their contents can never change after creation, only reassigned to point elsewhere.

## My Mistakes

Given the level of your questions, you're likely to assume that reassigning an attribute through one name (`mentor.level = "advanced"`) only affects that name. In reality, since `mentor` and `student` point at the same object, this change is visible through *both* names — worth testing directly to build the right intuition.

## Key Takeaways

- An object has identity, type, and state — a variable is only a name pointing at that object.
- Assignment (`=`) binds names to objects; it does not copy objects by default.
- Multiple names can reference the exact same object simultaneously.

## Interview Questions

**Easy**
- Q: What are the three defining characteristics of a Python object?
  A: Identity (its unique location in memory), type (the class it was built from), and value/state (its current attribute data).

**Medium**
- Q: If `a = Student("X")` and then `b = a`, do `a` and `b` refer to the same object or two different objects?
  A: The same object. `b = a` copies the reference, not the underlying object, so both names point at identical memory — mutating through one is visible through the other.

**Hard**
- Q: How can you check whether two variable names refer to the exact same object versus two objects that merely look equal?
  A: Use the `is` operator (identity comparison, checks if both names point to the same memory address) versus `==` (equality comparison, checks if their values are considered equal, which classes can customize via `__eq__`). Two separately created `Student("Irfan")` objects would be `==` only if `Student` defines custom equality logic, but they would never be `is` the same object.

**Expert**
- Q: Why does Python's small-integer caching (e.g. `a = 5; b = 5; a is b` often being `True`) not apply the same way to two separately constructed custom objects like `Student(...)`?
  A: CPython caches small integers (typically -5 to 256) and interns some strings as a memory optimization, since these immutable values are extremely common and safe to share. Custom class instances are mutable in general and each call to the constructor is expected to produce a genuinely distinct object with its own identity and independent state, so Python never applies this kind of caching to user-defined class instances — every `Student(...)` call always allocates a brand-new object.
