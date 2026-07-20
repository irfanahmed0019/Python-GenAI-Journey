import os
from dotenv import load_dotenv

load_dotenv()

API_KEY=os.getenv("MISTRAL_API_KEY")

MODEL="mistral-small-latest"
