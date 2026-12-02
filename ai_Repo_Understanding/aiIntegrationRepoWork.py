from google import genai
from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv()

GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found!")
else:
    print("Loaded...")

client= genai.Client()

BASE_DIR= Path(__file__).resolve().parent.parent
SKILL_DIR= BASE_DIR/"Skills"

def load_skill(skill_name: str):
    skill_path= SKILL_DIR / f"{skill_name}.md"
    with open(skill_path, "r", encoding="utf-8") as r:
        content = r.read()
        return content

def get_available_skills():
    available_skills=[]
    
    skill_files= SKILL_DIR.glob("*.md")
    
    for skill_file in skill_files:
        content= skill_file.read_text(encoding="utf-8")
        metadata= content.split("---------------------------",2)
        
        if len(metadata)>= 3:
            available_skills.append(metadata[1].strip())

    return available_skills

def writting_prompt_Github_data_structure(prompt: str, model_name: str= "gemini-2.5-flash") -> str:
    pull_request_skill= load_skill("pull-request-analysis")
    readme_skill= load_skill("readme-file-readers")
    issue_analysis_skill= load_skill("issue-analysis")
    
    available_skills=get_available_skills(),
    
    response= client.models.generate_content(
        model= model_name,
        contents= [
            "Available_skills: \n",
            str(available_skills),
            pull_request_skill,
            readme_skill,
            issue_analysis_skill,
            prompt
        ],
        config= {
            "system_instruction": "You are a factual github intelligence assistant. Answer the question in perfect way, truthfully and pefectly within the context. Give the answer in certain format with the help of using your skill that's help you more and more. If you can't found the answer within the context, reply with: 'I do not have sufficient information. Could you please suggest me to the another option or question related to this.'  ",
            "temperature": 0.1,
            "max_output_tokens": 1500,
        }
    )
    return response.text

if __name__ == "__main__":
    prompt = """
    Analyze the following repository:
    microsoft/vscode

    Explain its purpose and the technologies it uses.
    """

    result = writting_prompt_Github_data_structure(prompt)

    print("\n========== GEMINI RESPONSE ==========\n")
    print(result)