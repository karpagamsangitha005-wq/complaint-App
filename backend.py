from fastapi import FastAPI
from database import get_db
from ai_engine import classify_complaint
app = FastAPI(title="Smart Government Grievance API")
@app.get("/")
def root(): return {"status": "Smart Government API Running"}