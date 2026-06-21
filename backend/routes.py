from fastapi import APIRouter, Depends, HTTPException
from dependencies import verify_api_key
from models import LogRequest, APIResponse
from groq_service import analyze_log
from supabase_service import save_analysis, get_history

router = APIRouter()

@router.post("/analyze", response_model=APIResponse)
async def analyze(request: LogRequest, api_key: str = Depends(verify_api_key)):
    """Receives log_text, performs LLM analysis, saves to Supabase, and returns record."""
    try:
        try:
            result = analyze_log(request.log_text)
        except RuntimeError:
            raise HTTPException(status_code=502, detail="LLM analysis failed. Please try again.")

        payload = {**result, "log_text": request.log_text}
        try:
            saved = save_analysis(payload)
        except RuntimeError:
            raise HTTPException(status_code=503, detail="Failed to save analysis. Please try again.")

        return APIResponse(
            success=True,
            message="Log analyzed successfully",
            data=saved
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Unexpected error occurred")

@router.get("/history", response_model=APIResponse)
async def history(api_key: str = Depends(verify_api_key)):
    """Fetches the last 10 log analysis records from Supabase."""
    try:
        try:
            records = get_history()
        except RuntimeError:
            raise HTTPException(status_code=503, detail="Failed to fetch history. Please try again.")

        return APIResponse(
            success=True,
            message="History fetched successfully",
            data=records
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Unexpected error occurred")
