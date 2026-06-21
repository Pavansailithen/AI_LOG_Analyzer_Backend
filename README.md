# AI Log Analyzer API

An API backend for parsing, analyzing, and diagnosing application logs using Large Language Models.

## Tech Stack
- **Framework**: FastAPI
- **LLM Provider**: Groq LLM (llama-3.3-70b-versatile)
- **Database**: Supabase
- **Validation**: Pydantic v2
- **Runtime**: Python 3.11

## Live Deployment
- **API URL**: https://ai-log-analyzer-backend-2trg.onrender.com

## Authentication
All endpoints except `/health` require authentication. Requests must include the `X-API-Key` header with a valid API key matching the configured `API_SECRET_KEY` environment variable.

Header format:
```http
X-API-Key: <your_secret_api_key>
```

## API Endpoints

| Method | Path | Auth Required | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/analyze` | Yes | Uploads and analyzes application logs using LLM analysis. |
| `GET` | `/api/history` | Yes | Retrieves the history list of analyzed logs from the database. |
| `GET` | `/health` | No | Health check endpoint returning the database and service status. |

## Environment Variables

| Variable | Description | Required |
| :--- | :--- | :--- |
| `GROQ_API_KEY` | API token for accessing Groq LLM services. | Yes |
| `SUPABASE_URL` | Endpoint URL for the Supabase database instance. | Yes |
| `SUPABASE_KEY` | Public/anon service role key for Supabase requests authentication. | Yes |
| `API_SECRET_KEY` | Token value expected in the `X-API-Key` header. | Yes |

## Local Setup

### Prerequisites
- Python 3.11 installed.

### Installation Steps

1. Clone the repository and navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the backend root directory using the environment variables listed above.

5. Start the local development server:
   ```bash
   uvicorn main:app --reload
   ```
   The local API server will be available at `http://127.0.0.1:8000`.
