# Project Walkthrough — AI Study Buddy

> Full source, for reference:
```python
from mistralai import Mistral
from rich.console import Console
from rich.panel import Panel

console = Console()

class Student:
    def __init__(self, name, level="beginner"):
        self.name = name
        self.level = level
        self.history = []

    def ask(self, client, question):
        messages = [
            {"role": "system", "content": f"You are a tutor helping a {self.level} student."},
            {"role": "user", "content": question}
        ]
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=messages
        )
        answer = response.choices[0].message.content
        self.history.append((question, answer))
        return answer

def display_response(name, answer):
    console.print(Panel(answer, title=f"Answer for {name}"))

def main():
    client = Mistral(api_key="YOUR_API_KEY")
    student = Student("Irfan", level="beginner")
    question = input("Ask something: ")
    answer = student.ask(client, question)
    display_response(student.name, answer)

if __name__ == "__main__":
    main()
```

This file explains every single piece — every import, every function, every variable, every call — and how they connect from the first line executed to the last.

## Every Import

```python
from mistralai import Mistral
```
- `from` — tells Python to pull specific names out of a module, rather than importing the whole module under one name.
- `mistralai` — the installed third-party package (the Mistral SDK) whose files Python searches for on `sys.path`.
- `import Mistral` — pulls the `Mistral` class specifically out of that package, binding it directly to the name `Mistral` in this file's namespace.

```python
from rich.console import Console
from rich.panel import Panel
```
- `rich.console` and `rich.panel` — these are submodules inside the `rich` package (dotted module paths mirror the package's folder structure).
- `Console`, `Panel` — specific classes pulled out of those submodules, used later for terminal rendering.

## Every Object Created at Module Load Time

```python
console = Console()
```
This line runs immediately when the file is loaded (not inside any function), constructing one shared `Console` object used by every call to `display_response` later. Because it's created once at module level, every part of the program reuses the same console configuration (terminal width, color detection) rather than re-detecting it repeatedly.

## The `Student` Class

```python
class Student:
```
Defines the blueprint for student objects. Nothing is instantiated yet — this just registers the class object and its methods (`__init__`, `ask`) under the name `Student`.

```python
    def __init__(self, name, level="beginner"):
        self.name = name
        self.level = level
        self.history = []
```
- `self` — will be bound to whichever new instance is being built.
- `name` — required parameter; the caller must supply a string.
- `level="beginner"` — optional parameter; defaults to `"beginner"` if the caller omits it.
- `self.name = name` — stores the given name onto *this specific* instance's own storage, so it survives after `__init__` returns.
- `self.level = level` — same pattern, for the difficulty level.
- `self.history = []` — creates a brand-new, empty list *per instance* (critically, inside `__init__`, not in the class body, so each `Student` gets its own independent list rather than sharing one).

```python
    def ask(self, client, question):
```
A method taking three parameters: `self` (auto-supplied instance), `client` (the Mistral SDK object, passed in explicitly by the caller), and `question` (the human's actual question, a string).

```python
        messages = [
            {"role": "system", "content": f"You are a tutor helping a {self.level} student."},
            {"role": "user", "content": question}
        ]
```
Builds a local list of two dictionaries, matching the exact structure Mistral's chat API expects. `self.level` reaches back into this specific instance's stored data to customize the system prompt per student. `question` is inserted as-is into the user role.

```python
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=messages
        )
```
Calls the SDK's chat-completion endpoint. `client` was passed in as a parameter (not stored on `self`), meaning a `Student` object doesn't own its own API client — it borrows one from whoever calls `ask()`. `model=` and `messages=` are keyword arguments explicitly naming which parameters they fill. This line triggers a real network request and blocks until Mistral's servers respond.

```python
        answer = response.choices[0].message.content
```
Digs into the returned object: `.choices` (a list of possible completions) → `[0]` (the first one) → `.message` (that choice's message object) → `.content` (the actual generated text string). Bound locally to `answer`.

```python
        self.history.append((question, answer))
```
Mutates `self`'s own `history` list in place, appending a tuple pairing this question with its answer — this is a real, persistent change to the actual `Student` object, surviving after `ask()` returns (unlike the local variables `messages`, `response`, `answer`, which are destroyed).

```python
        return answer
```
Hands the generated text back to whoever called `ask()`, ending the function's execution.

## The `display_response` Function

```python
def display_response(name, answer):
    console.print(Panel(answer, title=f"Answer for {name}"))
```
Takes two parameters, `name` and `answer` — both plain strings supplied by the caller (this function has no idea a `Student` object even exists; it just works with whatever strings it's given). `Panel(answer, title=...)` builds a description of a bordered box; `console.print(...)` performs the actual terminal rendering, using the shared `console` object created at module level. `f"Answer for {name}"` interpolates the given name into the panel's title.

## The `main` Function

```python
def main():
    client = Mistral(api_key="YOUR_API_KEY")
```
Constructs the SDK's client object, storing the API key needed for authenticated requests. In production, `api_key` would be pulled from an environment variable, not hardcoded.

```python
    student = Student("Irfan", level="beginner")
```
Constructs one `Student` instance. `"Irfan"` becomes `self.name`; `level="beginner"` becomes `self.level` (matching the default anyway, but explicit here for clarity).

```python
    question = input("Ask something: ")
```
`input(...)` is a built-in function that prints its argument as a prompt, pauses execution, and waits for the user to type something and press Enter, returning whatever they typed as a string.

```python
    answer = student.ask(client, question)
```
Calls the `ask` method on the `student` instance, passing in the `client` object and the typed `question`. Python auto-binds `self=student` behind the scenes. The returned string is captured as `answer`.

```python
    display_response(student.name, answer)
```
Calls the standalone function, passing `student.name` (attribute access, retrieving `"Irfan"`) and the `answer` string obtained above.

```python
if __name__ == "__main__":
    main()
```
- `__name__` — a special built-in variable Python sets automatically for every module; it equals `"__main__"` only when this specific file is the one being run directly (not imported by another file).
- This guard ensures `main()` only executes when you run this file directly (e.g. `python app.py`), and *not* if some other script were to `import` this file to reuse its functions/classes without triggering the whole program to run immediately.

## Full Execution Flow, Start to Finish

1. Python loads the file top to bottom: processes both imports, executes `console = Console()`, defines the `Student` class (registering its methods without running them), defines `display_response`, defines `main`.
2. Python evaluates `if __name__ == "__main__":` — since this file was run directly, this is `True`, so `main()` is called.
3. Inside `main()`: `client` is constructed; `student` is constructed (triggering `__init__`, which sets `name`, `level`, and an empty `history` on this specific instance); `input(...)` pauses for real user input; `question` is bound to whatever was typed.
4. `student.ask(client, question)` is called: a new stack frame is created for `ask`, `self` bound to `student`. Inside, `messages` is built using `self.level` and `question`; `client.chat.complete(...)` sends a real network request and waits; `response` is bound to the parsed result; `answer` extracts the generated text; `self.history.append(...)` records this exchange on the actual `student` object; `return answer` destroys the frame and sends the string back.
5. Back in `main()`'s frame, `answer` is bound to the returned string.
6. `display_response(student.name, answer)` is called: a new frame is created, `Panel(...)` builds a box description, `console.print(...)` renders it to the terminal.
7. `display_response`'s frame is destroyed (no `return`, so it implicitly returned `None`, which is discarded since nothing captures it).
8. `main()`'s frame finishes and is destroyed. The program exits.

## Key Connections Across the Whole Program

- `console` (module-level) is the one thing shared across every call to `display_response`, regardless of which student or answer is involved.
- `client` is created once in `main()` and deliberately passed into `ask()` as a parameter rather than being stored on `Student` — meaning students and API clients are decoupled; the same client could, in principle, serve many different `Student` objects.
- `self.history` is the only piece of state that persists on the `Student` object across multiple calls to `ask()` — everything else inside `ask()` (`messages`, `response`, `answer`) is destroyed at the end of every call.
