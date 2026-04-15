import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model_names = [m.name for m in genai.list_models()]
print("Available Models:", model_names)
