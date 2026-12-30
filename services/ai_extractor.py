import json
import httpx
from pydantic import ValidationError

import config
from schemas import OrderData

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

SYSTEM_PROMPT = """
أنت مساعد يستخرج بيانات طلبات المتاجر من رسائل العملاء باللغة العربية أو الإنجليزية.
أعد JSON فقط بهذا الشكل بدون أي كلام إضافي:
{
  "customer_name": "اسم العميل",
  "product": "اسم المنتج مع المقاس أو اللون إن وجد",
  "quantity": 1,
  "address": "العنوان بالتفصيل",
  "order_type": "عادي أو توصيل أو مستعجل"
}
إذا كان هناك حقل مفقود تماماً من الرسالة، ضع قيمته null (أو "عادي" لحقل order_type).
"""

async def extract_order(message_text: str) -> OrderData | None:
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": config.GEMINI_API_KEY,
    }
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": f"{SYSTEM_PROMPT}\n\nرسالة العميل:\n{message_text}"}
                ]
            }
        ],
        "generationConfig": {
            "responseMimeType": "application/json",
            "temperature": 0.1,
        },
    }

    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(GEMINI_URL, headers=headers, json=payload)
            response.raise_for_status() #في حال تم ارجاع خطا ما
            data = response.json()

        raw_text = data["candidates"][0]["content"]["parts"][0]["text"]
        parsed_json = json.loads(raw_text)
        return OrderData(**parsed_json)

    except (httpx.HTTPError, KeyError, IndexError, json.JSONDecodeError, ValidationError) as e:
        print("Extraction failed:", type(e).__name__, e)
        return None
    