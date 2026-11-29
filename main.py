import os
import re
import json
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(title="BolKhata - Voice Business OS")

ledger = [
    {"id": 1, "customer": "Sharma Traders", "item": "20 Box Cooking Oil", "amount": 15000, "type": "Udhaar"},
    {"id": 2, "customer": "Verma Medical", "item": "Paracetamol Strips", "amount": 2400, "type": "Paid"},
]

class VoiceEntry(BaseModel):
    text: str

def fallback_parse(text: str):
    amount_match = re.search(r'(\d[\d,]*)', text)
    amount = int(amount_match.group(1).replace(',', '')) if amount_match else 500
    
    lower_text = text.lower()
    tx_type = "Udhaar" if any(w in lower_text for w in ["udhaar", "udhar", "baaki", "baki", "credit", "pending"]) else "Paid"
    
    words = text.strip().split()
    customer = " ".join(words[:2]).title() if len(words) >= 2 else "Walk-in Customer"
    
    return {
        "customer": customer,
        "item": text[:45] + ("..." if len(text) > 45 else ""),
        "amount": amount,
        "type": tx_type
    }

def ai_parse(text: str):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return fallback_parse(text)
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"""
        Extract business ledger details from this Hinglish/Hindi/English spoken text: "{text}"
        Return ONLY valid JSON with keys:
        - "customer": string (person or shop name, default "Walk-in Customer")
        - "item": string (goods or service mentioned)
        - "amount": integer (rupees amount, default 0)
        - "type": "Udhaar" or "Paid"
        """
        response = model.generate_content(prompt)
        cleaned = response.text.strip().removeprefix("```json").removesuffix("```").strip()
        return json.loads(cleaned)
    except Exception:
        return fallback_parse(text)

@app.get("/", response_class=HTMLResponse)
def serve_home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/api/ledger")
def get_ledger():
    return ledger

@app.post("/api/parse")
def add_entry(entry: VoiceEntry):
    parsed = ai_parse(entry.text)
    new_record = {
        "id": len(ledger) + 1,
        "customer": parsed.get("customer", "Customer"),
        "item": parsed.get("item", entry.text),
        "amount": int(parsed.get("amount", 0)),
        "type": parsed.get("type", "Udhaar")
    }
    ledger.insert(0, new_record)
    return new_record
