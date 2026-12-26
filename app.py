import hashlib, json, sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from extract import extract
from checks import check

app = FastAPI()
db = sqlite3.connect("orders.db", check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, hash TEXT UNIQUE, message TEXT, data TEXT, status TEXT)")

class Msg(BaseModel):
    text: str

@app.post("/orders")
def create(m: Msg):
    h = hashlib.sha256(" ".join(m.text.lower().split()).encode()).hexdigest()
    if db.execute("SELECT 1 FROM orders WHERE hash=?", (h,)).fetchone():
        raise HTTPException(409, "duplicate message")
    order = extract(m.text)
    if not order.is_order:
        return {"status": "ignored"}
    result = check(order)
    with db:
        cur = db.execute("INSERT INTO orders(hash,message,data,status) VALUES(?,?,?,?)",
            (h, m.text, json.dumps({**order.model_dump(), **result}), result["status"]))
    return {"id": cur.lastrowid, **result}

@app.post("/orders/{oid}/{action}")
def decide(oid: int, action: str):
    new = {"approve": "approved", "reject": "rejected"}.get(action)
    if not new: raise HTTPException(404, "use approve or reject")
    with db:
        n = db.execute("UPDATE orders SET status=? WHERE id=? AND status IN ('awaiting_approval','needs_review')", (new, oid)).rowcount
    if not n: raise HTTPException(409, "not pending")
    return {"reply": f"Order #{oid} {new}."}
