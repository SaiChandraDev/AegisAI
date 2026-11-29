from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from log_analyzer.structured_analyzer import analyze_logs
from log_analyzer.incident_grouper import group_incidents
from log_analyzer.timeline import reconstruct_timeline


app = FastAPI(
    title="AegisAI API",
    description="API for log analysis, incident grouping, and timeline reconstruction",
    version="0.1.0",
)


class AnalyzeRequest(BaseModel):
    log_text: str = Field(
        min_length=1,
        max_length=1_000_000,
        description="Raw log content to analyze",
    )

    @field_validator("log_text")
    @classmethod
    def validate_log_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Log content cannot be empty or whitespace")
        return value


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/analyze")
def analyze_log_content(request: AnalyzeRequest):
    lines = request.log_text.splitlines()

    logs, error_counts = analyze_logs(lines)

    if not logs:
        raise HTTPException(
            status_code=422,
            detail="No valid log entries found. Check the supported log format.",
        )

    incidents = group_incidents(logs)
    timeline = reconstruct_timeline(logs)

    return {
        "total_entries": len(logs),
        "error_count": sum(error_counts.values()),
        "logs": logs,
        "incidents": incidents,
        "timeline": timeline,
    }
