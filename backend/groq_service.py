import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("Missing GROQ_API_KEY in environment.")

groq_client = Groq(api_key=GROQ_API_KEY)

def analyze_log(log_text: str) -> dict:
    """Sends log text to Groq API and parses standard error diagnostics."""
    try:
        system_prompt = (
            "You are a senior DevOps engineer and log analysis expert.\n"
            "Analyze the provided log text and return a valid JSON object only. "
            "Do not include markdown backticks or text outside the JSON object.\n\n"
            "The JSON must contain exactly these 5 keys:\n"
            "- 'error_summary': string (max 2 sentences)\n"
            "- 'root_cause': string (max 2 sentences)\n"
            "- 'fix_suggestion': string (max 3 sentences)\n"
            "- 'severity': string (must be exactly 'low', 'medium', 'high', or 'critical')\n"
            "- 'affected_services': string (comma-separated list of services or files)\n"
        )
        
        user_message = f"Analyze this log and return structured JSON:\n\n{log_text}"
        
        completion = groq_client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.1,
            max_tokens=1000,
            response_format={"type": "json_object"}
        )
        
        response_content = completion.choices[0].message.content
        if not response_content:
            raise ValueError("Empty response")
            
        try:
            parsed = json.loads(response_content)
        except json.JSONDecodeError:
            raise ValueError("LLM returned invalid JSON")
            
        required_keys = {"error_summary", "root_cause", "fix_suggestion", "severity", "affected_services"}
        if not all(key in parsed for key in required_keys):
            raise ValueError("LLM returned incomplete analysis")
            
        return parsed
    except Exception as e:
        raise RuntimeError("Log analysis failed") from None