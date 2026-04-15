import os
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI(title="SignalClear API")

# Allow CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AlertRequest(BaseModel):
    transit_alert: str


@app.get("/")
async def serve_index():
    return FileResponse("index.html")


@app.get("/script.js")
async def serve_script():
    return FileResponse("script.js")


@app.post("/api/decode-alert")
async def decode_alert(request: AlertRequest):
    prompt = f"""You are a veteran urban transit dispatcher with 20 years of experience. The user will give you an official, vague transit alert. You must decode the jargon, estimate the real-world delay time based on typical urban transit patterns, and give them a definitive action. Output your response STRICTLY in Markdown format, following this exact structure:
### The Translation
(Explain in plain English what the jargon actually means, e.g., 'Switch failure means the tracks physically cannot route trains').
### Estimated Delay
(Give a realistic time frame, e.g., 'Expect to be stuck for 45 to 60 minutes').
### Your Next Move
(Start with exactly '🟢 STAY AND WAIT', '🟡 WALK TO ALTERNATE LINE', or '🔴 BAIL AND CALL RIDESHARE', followed by one sentence of tactical advice).

Alert to decode: {request.transit_alert}
"""
    try:
        response = model.generate_content(prompt)
        return {"markdown": response.text}
    except Exception as e:
        return {"markdown": f"### Error\nCould not decode the alert: {str(e)}"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
