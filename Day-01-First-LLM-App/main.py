import os

from dotenv import load_dotenv
from google import genai
from rich.console import Console
from rich.markdown import Markdown


console=Console()

#load env
load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
 
if not api_key:
    console.print("[bold red]Error:[/bold red] Gemini api key not found")
    raise SystemExit(1)

client=genai.Client(api_key=api_key)


while True:
    prompt=console.input("\n[bold green]Ask Gemini(type bye to stop) : [/bold green]")
    if prompt.strip().lower()=='exit':
        console.print("\n👋 Goodbye!\n")
        break
    try:
        response=client.models.generate_content(
            model='gemini-2.0-flash',
            contents=prompt
        )
        console.print("\n[bold cyan]Gemini:[/bold cyan]")
        console.print(Markdown(response.text))
        print("\n")
    except Exception as e:
        console.print(f"\n Error:{e}")

