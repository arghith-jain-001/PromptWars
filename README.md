# SignalClear 🚦

**SignalClear** is a Smart Mobility micro-solution designed to bridge the gap between vague, jargony transit alerts and clear, actionable commuter advice. Built during an 8-hour AI Hackathon, it leverages the Google Gemini API to translate official transit statements into realistic delays and tactical next steps.

---

## 🎯 The Problem
Transit agencies often issue alerts like:
> "Red Line delayed due to switch failure at Downtown Crossing."

To an everyday commuter, "switch failure" is meaningless. They need to know: *How long am I stuck here? Should I wait or get an Uber?*

## ✨ Features
- **Instant Translation**: Decodes transit jargon into plain English using the Gemini API.
- **Realistic Delay Estimation**: Provides a realistic timeframe for how long the delay will actually be, based on typical urban transit patterns.
- **Tactical Advice**: Tells you exactly what your next move should be (e.g., `🟢 STAY AND WAIT`, `🟡 WALK TO ALTERNATE LINE`, `🔴 BAIL AND CALL RIDESHARE`). 
- **Modern UI**: A sleek, high-contrast, mobile-first frontend built completely with vanilla HTML/CSS/JS.

---

## 🛠️ Tech Stack
**Frontend:**
- HTML5
- CSS3 (Vanilla, native variables, Flexbox)
- JavaScript (Vanilla, Fetch API)
- Marked.js (for rendering Markdown responses)

**Backend:**
- Python 3.11+
- [FastAPI](https://fastapi.tiangolo.com/) & Uvicorn (Lightning-fast API routing)
- Google Generative AI SDK (Gemini `gemini-2.5-flash`)
- Pydantic & python-dotenv

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.11 or higher installed on your machine.
- A **Gemini API Key** from [Google AI Studio / Google Cloud](https://aistudio.google.com/app/apikey). Ensure the Generative Language API is enabled for your project.

### 2. Installation
Clone the repository, then install the required Python dependencies:

```bash
pip install -r requirements.txt
```
*(Tip: If you're using `uv`, you can run `uv pip install -r requirements.txt` for faster installation.)*

### 3. Environment Setup
Create a `.env` file in the root directory and add your Google Gemini API Key:

```env
GEMINI_API_KEY="your_actual_api_key_here"
```

### 4. Running the Application
Start the FastAPI backend server (which also serves the frontend UI):

```bash
python main.py
```
*(Or use `uv run python main.py`)*

The terminal will tell you the server is running on `http://0.0.0.0:8000`.

### 5. Using SignalClear
1. Open your browser and navigate to: **http://localhost:8000**
2. Paste a confusing transit alert into the text area.
3. Click **"Decode Alert"**.
4. The backend will consult the AI dispatcher and return your tactical advice.

---

## 📁 Repository Structure
```
PromptWars/
├── main.py              # The FastAPI backend and Gemini integration logic
├── requirements.txt     # Python dependencies
├── index.html           # The main frontend structure and CSS styling
├── script.js            # Frontend logic and API fetching
├── .env                 # Environment variables (API Key)
└── README.md            # This documentation file
```

---
*Created for the PromptWars AI Hackathon — Decoding the daily commute.*
