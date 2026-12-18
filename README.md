# BolKhata — Voice-First Business & Udhaar Ledger for Indian MSMEs

**Hackathon:** Wispr Flow x Scaler (Round 2)  
**Theme:** Livelihoods and small business

## What It Does
BolKhata eliminates manual typing and English-only ERP barriers for Indian shopkeepers and small businesses. Users speak their daily transactions in Hinglish/Hindi (via built-in browser voice input or Wispr Flow), and BolKhata automatically structures the entry into a digital ledger (Customer, Item, Amount, Udhaar/Paid) with one-click WhatsApp payment reminders.

## Quick Start (Docker — Zero Secret Keys Required)
```bash
git clone <your-repo-url>
cd bolkhata
docker compose up --build
```
Open `http://localhost:8000` in your browser.

## Environment Variables (Optional)
- `GEMINI_API_KEY`: Optional Google Gemini API key for LLM-based entity extraction. If omitted, the app seamlessly uses its built-in deterministic Hinglish parser so evaluators can test immediately without API keys.
...
