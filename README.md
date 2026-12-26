# PO message to approval

A message becomes a structured order, code prices and checks it, a person approves.

## Run
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key         # PowerShell: $env:GEMINI_API_KEY="your_key"
    python make_cases.py
    pytest -q                              # no key needed
    python evals.py                        # Gemini free tier; takes several minutes
    uvicorn app:app --reload               # open http://127.0.0.1:8000/docs
----------------------------------------
## demo
    git clone https://github.com/swathimol/message-to-purchase-order.git
    cd message-to-purchase-order
    python -m pip install -r requirements.txt
    set GEMINI_API_KEY=your-key
    set MODEL=gemini-3.5-flash-lite
    python -m uvicorn app:app --reload
------------------------------------------------------------------------
## Design
The model only extracts. Pricing, limits and status are plain code.

## Known gaps (good things to fix yourself)
- Duplicate check matches only the same text, not the same order reworded.
- Dates are free text; "tomorrow" is not resolved.
- Item matching is exact apart from a trailing "s".
- No login on approve/reject. No WhatsApp or Zoho connection.
- Test cases are templated; add real-looking messy ones.

## Eval results
(Fill in after your runs: before change, after change, what broke.)

Free tier data may be used by Google: send made-up orders only. If you hit a daily limit or the model is unavailable, set MODEL to another free model.
<img width="934" height="403" alt="image" src="https://github.com/user-attachments/assets/01f88099-0ad8-4f5f-8991-78e27f6375a2" />
<img width="917" height="245" alt="image" src="https://github.com/user-attachments/assets/5611caad-f719-481a-9e1b-d263a719f27d" />
<img width="646" height="360" alt="image" src="https://github.com/user-attachments/assets/3a6a7ba1-4d81-4d5f-8a8f-76cf54dbaac3" />
<img width="750" height="386" alt="image" src="https://github.com/user-attachments/assets/6d05e7bf-7d98-466b-81b2-4bd92d3cb524" />
