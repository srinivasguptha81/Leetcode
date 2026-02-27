# ⚡ LeetCode AI Solver

A Chrome extension + FastAPI backend that captures any LeetCode problem and generates AI-powered solutions.

---

## Project Structure

```
leetcode-ai-solver/
├── backend/
│   ├── app/
│   │   ├── main.py         # FastAPI app entry point
│   │   ├── routes.py       # /api/solve endpoint
│   │   ├── ai_engine.py    # OpenAI call logic
│   │   ├── utils.py        # Prompt builder & response parser
│   │   └── config.py       # Settings from .env
│   ├── requirements.txt
│   └── .env                # Your API key goes here
│
├── extension/
│   ├── manifest.json
│   ├── content.js          # Scrapes LeetCode DOM
│   ├── background.js       # Calls backend API
│   ├── popup.html          # UI
│   ├── popup.js            # UI logic
│   ├── style.css           # Styling
│   └── icons/              # Add icon16.png, icon48.png, icon128.png
│
└── README.md
```

---

## Backend Setup

### 1. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

> **Note**: `pydantic-settings` is required but was not in the original requirements.txt — it has been added.

### 2. Configure your API key

Edit `backend/.env`:

```
OPENAI_API_KEY=sk-...your key here...
MODEL=gpt-4o
```

### 3. Run the server

```bash
cd backend
python -m uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`.

---

## Extension Setup

### 1. Add icons

Place three PNG icons into `extension/icons/`:
- `icon16.png` (16×16)
- `icon48.png` (48×48)
- `icon128.png` (128×128)

You can generate simple icons at [favicon.io](https://favicon.io) or use any image editor.

### 2. Load in Chrome

1. Open Chrome and go to `chrome://extensions/`
2. Enable **Developer mode** (top right toggle)
3. Click **Load unpacked**
4. Select the `extension/` folder

### 3. Use it

1. Navigate to any LeetCode problem page (e.g. `https://leetcode.com/problems/two-sum/`)
2. Click the extension icon
3. Select your language
4. Click **Generate Solution**
5. Use **Copy** to copy the code

---

## Notes

- The backend must be running locally for the extension to work.
- The extension uses `chrome.tabs.sendMessage` to communicate with the content script, which scrapes the problem description from the LeetCode DOM.
- If the problem doesn't extract correctly (LeetCode updates their DOM), adjust the selectors in `content.js`.