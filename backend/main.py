import os, json
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic_settings import BaseSettings, SettingsConfigDict
from dependencies import verify_api_key

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")
    GROQ_API_KEY: str
    SUPABASE_URL: str
    SUPABASE_KEY: str
    API_SECRET_KEY: str
    ALLOWED_ORIGINS: str = "http://localhost:3000"

settings = Settings()

app = FastAPI(
    title="AI Log Analyzer API",
    version="1.0.0",
    description="Accepts application logs, returns structured error analysis and fix suggestions"
)

try:
    origins = json.loads(settings.ALLOWED_ORIGINS)
except (ValueError, TypeError):
    origins = [o.strip() for o in settings.ALLOWED_ORIGINS.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*", "X-API-Key"],
)

async def verify_api_key(x_api_key: str = Header(None, alias="X-API-Key")):
    if not x_api_key or x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or missing API key")
    return x_api_key

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"success": False, "message": exc.detail, "data": None})

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"success": False, "message": "Internal server error", "data": None})

# Import and include the routes router
from routes import router
app.include_router(router, prefix="/api")

@app.get("/health")
async def health():
    return {
        "success": True,
        "message": "AI Log Analyzer API is running",
        "data": {"status": "healthy", "version": "1.0.0"}
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
