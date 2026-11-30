from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found!")
else:
    print("Loaded...")

client= genai.Client()

def writting_prompt_Github_data_structure(prompt: str, model_name: str= "gemini-2.5-flash") -> str:
    response= client.model.generate_content(
        model= model_name,
        contents= prompt,
        config= {
            "temperature": 0.1,
            "max_output": 1500,
            
            
        }
    )
    return response.text



