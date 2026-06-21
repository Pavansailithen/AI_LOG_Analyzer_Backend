import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("Missing Supabase credentials in environment.")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def save_analysis(data: dict) -> dict:
    """Inserts a single log analysis record into the analyses table."""
    try:
        fields = {
            "log_text", "error_summary", "root_cause", 
            "fix_suggestion", "severity", "affected_services"
        }
        payload = {k: v for k, v in data.items() if k in fields}
        response = supabase.table("analyses").insert(payload).execute()
        if not response.data:
            raise Exception("No data returned")
        return response.data[0]
    except Exception:
        raise RuntimeError("Failed to save analysis") from None

def get_history() -> list:
    """Fetches the last 10 log analysis records without log_text."""
    try:
        response = (
            supabase.table("analyses")
            .select("id, error_summary, root_cause, fix_suggestion, severity, affected_services, created_at")
            .order("created_at", desc=True)
            .limit(10)
            .execute()
        )
        return response.data
    except Exception:
        raise RuntimeError("Failed to fetch history") from None
