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

def load_skill(skill_name: str):
    with open(f"{skill_name}.md", "r", encoding="utf-8") as r:
        content = r.read()
        return content
    

def writting_prompt_Github_data_structure(prompt: str, model_name: str= "gemini-2.5-flash") -> str:
    pull_request_skill= load_skill("pull-request-analysis"),
    readme_skill= load_skill("readme-file-readers"),
    issue_analysis_skill= load_skill("issue-analysis")
    response= client.models.generate_content(
        model= model_name,
        contents= [
            pull_request_skill,
            readme_skill,
            issue_analysis_skill,
            prompt
        ],
        config= {
            "system_instruction": "You are a factual github intelligence assistant. Answer the question in perfect way, truthfully and pefectly within the context. If you can't found the answer within the context, reply with: 'I do not have sufficient information. Could you please suggest me to the another option or question related to this.'  ",
            "temperature": 0.1,
            "max_output_tokens": 1500,
        }
    )
    return response.text
