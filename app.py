from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from analysis_utils import analyze_python_code
from llm_clients import call_claude

app = FastAPI(title="Context-Aware Code Tutor")

app.mount("/static", StaticFiles(directory="static"), name="static")


class AnalyzeRequest(BaseModel):
    language: str
    code: str


@app.get("/", response_class=HTMLResponse)
def serve_ui():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/analyze")
def analyze_code(req: AnalyzeRequest):
    code = req.code

    static_analysis = analyze_python_code(code)
    tutor_feedback = call_claude(code, static_analysis)

    return JSONResponse({
        "analysis": static_analysis,
        "tutor": tutor_feedback
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)