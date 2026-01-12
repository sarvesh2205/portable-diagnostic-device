from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import requests

# ================= CONFIG =================
SUPABASE_URL = "https://etdmrhdphincpgebpdpa.supabase.co"
SUPABASE_KEY = "sb_publishable_Yu3UYqnAErhh5nGOUcb91g_opZAv3vN"  # service 
AES_KEY = ord('K')
# ==========================================

app = FastAPI(title="Portable Diagnostic IoT Backend")

# -------- AES decrypt (XOR simulation) -----
def aes_decrypt(encrypted_data: str) -> str:
    return "".join(chr(ord(c) ^ AES_KEY) for c in encrypted_data)

# -------- Request model --------------------
class EncryptedPayload(BaseModel):
    device_id: str
    encrypted_data: str
    timestamp: datetime   # ✅ FIXED (Option B)

# -------- Upload endpoint ------------------
@app.post("/upload")
def upload_data(data: EncryptedPayload):
    print("🔥 DATA RECEIVED FROM WOKWI 🔥")
    decrypted = aes_decrypt(data.encrypted_data)

    url = f"{SUPABASE_URL}/rest/v1/diagnostic_data"
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation"
    }

    payload = {
        "device_id": data.device_id,
        "encrypted_data": data.encrypted_data,
        # Supabase accepts ISO timestamps directly
        "timestamp": data.timestamp.isoformat()
    }

    response = requests.post(url, json=payload, headers=headers)

    return {
        "supabase_status": response.status_code,
        "supabase_response": response.json() if response.text else None,
        "decrypted_preview": decrypted
    }

# -------- Read endpoint --------------------
@app.get("/data")
def get_data():
    url = f"{SUPABASE_URL}/rest/v1/diagnostic_data"
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}"
    }
    response = requests.get(url, headers=headers)
    return response.json()

