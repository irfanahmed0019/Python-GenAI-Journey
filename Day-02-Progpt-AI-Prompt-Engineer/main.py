import os
from mistralai.client import Mistral

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from config import API_KEY,MODEL
from prompt_engineer import META_PROMPT

console=Console()

client=Mistral(api_key=API_KEY) 

def generate_system_prompt(user_task):
    response=client.chat.complete(
        model=MODEL,
        messages=[
            {
                "role":"system",
                "content":META_PROMPT
            },
            {
                "role":"user",
                "content":user_task
            }
        ]
    )
    return response.choices[0].message.content

def ask_llm(system_prompt,user_task):
    response=client.chat.complete(
        model=MODEL,
        messages=[
            {
                "role":"system",
                "content":system_prompt
            },
            {
                "role":"user",
                "content":user_task
            }
        ]
    )
    return response.choices[0].message.content

console.print(
    Panel.fit(
        "🚀 Progpt\n\nAI Prompt Engineer",
        style="cyan"
    )
)

while True:
    print("Enter exit to exit")
    task=input("\nYou : ")
    if task.lower() == "exit":
        console.print("\n👋 Goodbye!\n")
        break

    console.print("\n[bold yellow]Generating System Prompt.....[/bold yellow]")
    system_prompt=generate_system_prompt(task)

    console.print(
        Panel(
            Markdown(system_prompt),
            title="Generated System Prompt",
            border_style="green"
        )
    )

    console.print("\n[bold cyan]Generating Final Response...[/bold cyan]")
    answer=ask_llm(system_prompt,task)
    console.print(
        Panel(
            Markdown(answer),
            title="AI Response",
            border_style="blue"
        )
    )