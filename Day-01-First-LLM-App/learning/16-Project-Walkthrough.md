# 🚀 Project Walkthrough – Building My First Gemini Chatbot

---

# 🎯 Project Goal

After learning the fundamentals of Artificial Intelligence, Machine Learning, Deep Learning, Transformers, LLMs, APIs, SDKs, Environment Variables, and the Rich library, I wanted to build my first real Generative AI application.

The goal of this project was simple:

> **Create a chatbot that accepts a user's question, sends it to Google's Gemini model, and displays the AI-generated response in the terminal.**

Although the application is small, it introduced me to almost every important concept used in modern AI applications.

---

# 📂 Final Project Structure

```
hello_llm/

│

├── main.py

├── .env

├── requirements.txt

└── README.md
```

Each file has a specific purpose.

---

# 📄 The Complete Code

```python
import os

from dotenv import load_dotenv
from google import genai
from rich.console import Console
from rich.markdown import Markdown

console = Console()

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    console.print("[bold red]Error:[/bold red] Gemini API Key not found.")
    raise SystemExit(1)

client = genai.Client(api_key=api_key)

while True:

    prompt = input("Ask Gemini (type 'exit' to stop): ")

    if prompt.strip().lower() == "exit":
        console.print("\n👋 Goodbye!\n")
        break

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        console.print("\n[bold cyan]Gemini:[/bold cyan]")
        console.print(Markdown(response.text))
        print()

    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
```

---

# 🔍 Code Walkthrough

---

## Step 1 — Importing Required Libraries

```python
import os
```

### What I Initially Thought

I thought `os` was only used for creating folders and files.

### What I Learned

The `os` module allows Python to communicate with the operating system.

In this project, it is used to retrieve environment variables.

Without it,

this line would not work.

```python
os.getenv("GEMINI_API_KEY")
```

---

```python
from dotenv import load_dotenv
```

### Why Do We Need This?

This reads the `.env` file.

It loads all variables into the program's environment.

Without this,

Python cannot find my API Key stored in `.env`.

---

```python
from google import genai
```

### What I Initially Thought

I thought this imported Gemini itself.

### What Actually Happens

This imports Google's **GenAI SDK**.

The SDK communicates with Google's cloud servers.

The Gemini model is **not** downloaded to my laptop.

---

```python
from rich.console import Console
from rich.markdown import Markdown
```

These imports allow the chatbot to display responses beautifully.

Instead of plain text,

Rich renders Markdown formatting inside the terminal.

---

# Step 2 — Creating a Console

```python
console = Console()
```

### Why Do We Need This?

This creates an object that controls terminal output.

Instead of using

```python
print()
```

we can use

```python
console.print()
```

which supports colors, Markdown, tables, and much more.

---

# Step 3 — Loading Environment Variables

```python
load_dotenv()
```

This searches for

```
.env
```

reads it,

and loads every variable into memory.

Example

```
GEMINI_API_KEY=AIza...
```

Now Python can access this value.

---

# Step 4 — Reading the API Key

```python
api_key = os.getenv("GEMINI_API_KEY")
```

This retrieves the value stored inside

```
.env
```

The returned value is stored inside

```python
api_key
```

Now the SDK can authenticate with Google.

---

# Step 5 — Validating the API Key

```python
if not api_key:
```

I learned that software should never assume everything is configured correctly.

If the API key is missing,

the chatbot immediately stops.

```python
raise SystemExit(1)
```

This prevents confusing errors later.

---

# Step 6 — Creating the Gemini Client

```python
client = genai.Client(api_key=api_key)
```

### What I Initially Thought

I thought this created Gemini.

### Reality

It only creates a communication client.

Think of it like opening a communication channel with Google's servers.

The AI model still runs inside Google's cloud.

---

# Step 7 — Infinite Chat Loop

```python
while True:
```

This allows the chatbot to keep asking questions.

Without it,

the chatbot would answer only once.

---

# Step 8 — Reading User Input

```python
prompt = input(...)
```

The user's question is stored inside

```python
prompt
```

Example

```
Explain Python.
```

---

# Step 9 — Exit Condition

```python
if prompt.strip().lower() == "exit":
```

This checks whether the user wants to quit.

`.strip()`

removes unnecessary spaces.

`.lower()`

converts everything to lowercase.

So these all work:

```
EXIT

Exit

exit

 Exit
```

---

# Step 10 — Sending the Prompt

```python
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)
```

This is the most important line in the project.

Behind the scenes,

```
Python

↓

Google SDK

↓

Gemini API

↓

Google Cloud

↓

Gemini Model

↓

AI Response

↓

Python
```

My computer does **not** generate the answer.

Google's servers do.

---

# Step 11 — Displaying the Response

```python
console.print(
    Markdown(response.text)
)
```

Gemini returns Markdown.

Rich converts that Markdown into beautiful terminal output.

Without Rich,

the formatting would look much simpler.

---

# Step 12 — Error Handling

```python
except Exception as e:
```

If something goes wrong,

for example,

- No internet
- Invalid API Key
- API limit exceeded
- Wrong model name

the chatbot displays an error instead of crashing unexpectedly.

---

# 🧠 Complete Internal Workflow

```
User

↓

Python Program

↓

Read .env

↓

API Key

↓

Google GenAI SDK

↓

Gemini API

↓

Google Cloud

↓

Gemini Model

↓

Generated Response

↓

Google GenAI SDK

↓

Rich Markdown

↓

Beautiful Terminal Output

↓

User
```

---

# 🌟 Challenges I Faced

While building this project, I encountered several problems.

### Missing Modules

```
ModuleNotFoundError
```

I learned how to install missing Python packages.

---

### Missing API Key

```
Gemini API Key not found
```

This taught me why environment variables are important.

---

### API Quota Errors

```
429 RESOURCE_EXHAUSTED
```

I learned that cloud AI services enforce rate limits and quotas.

---

### Wrong Model Name

```
404 Model Not Found
```

I discovered that model availability can change and that I should check the supported models.

---

### Infinite Loop Bugs

At one point, I placed the `input()` statement outside the `while` loop.

The chatbot kept sending the same prompt repeatedly.

Fixing this helped me understand how loops work.

---

# 📚 Concepts Used in This Project

By building this simple chatbot, I applied many concepts:

- Python
- Virtual Environments
- Environment Variables
- `.env` Files
- API Keys
- Google GenAI SDK
- Gemini API
- Rich Library
- Markdown Rendering
- Loops
- Conditional Statements
- Exception Handling
- Large Language Models
- Transformers
- Tokens
- Cloud-Based AI

---

# 📝 What I Learned from This Project

Before building this chatbot,

I believed AI applications were extremely complicated.

After completing the project,

I realized that modern SDKs make AI development much more accessible.

Although my Python code contains only a few lines,

behind the scenes it communicates with Google's cloud infrastructure, authenticates using an API key, sends prompts, receives AI-generated responses, and renders them beautifully in the terminal.

More importantly, this project helped me connect the theory I learned—Artificial Intelligence, Neural Networks, Transformers, APIs, SDKs, and Environment Variables—with a working application.

It became my first practical step into the world of Generative AI.

---

# 🎯 Final Reflection

This project may look simple, but it represents an important milestone in my learning journey.

It taught me that building AI applications is not about writing thousands of lines of code. It is about understanding how different technologies work together.

By the end of this project, I was no longer just using an AI chatbot—I understood how my own Python program could communicate with a Large Language Model through the Google GenAI SDK and API.

This project marks the beginning of my journey into building real-world Generative AI applications.
