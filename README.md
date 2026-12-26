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
