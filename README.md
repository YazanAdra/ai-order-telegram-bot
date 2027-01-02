# AI Order & CRM Telegram Bot (`v1.1.0`)

بوت تلغرام ذكي مع واجهة **FastAPI** لتنظيم طلبات متاجر السوشال ميديا: يحوّل رسائل العملاء العشوائية (بالعربية أو الإنجليزية) تلقائياً إلى بيانات طلب منظّمة باستخدام **Google Gemini API**، ويتحقق منها عبر **Pydantic**، ويحفظها في **SQLite**، ويرسل بطاقة طلب مرتبة إلى قناة إدارة خاصة، مع **API / Webhook محمي بمفتاح `X-API-Key`** يعمل على نفس قاعدة البيانات.

A Telegram bot paired with a **FastAPI** service for social media stores that extracts structured order data from free-form Arabic/English messages using **Google Gemini API**, validates it with **Pydantic**, stores it in **SQLite**, notifies a private Telegram channel, and exposes a **protected `X-API-Key` webhook/API** sharing the same database.

---

## ✨ الميزات الحالية (`v1.1.0`)
- **استخراج ذكي للطلبات (`AI Extraction`):** فهم الرسائل الطبيعية وتحويلها إلى `JSON` (الاسم، المنتج، الكمية، العنوان، نوع الطلب) عبر `Gemini REST API` (`gemini-3.5-flash-lite`) باستخدام `httpx`.
- **تحقق صارم من البيانات (`Pydantic`):** رفض الطلبات الناقصة أو الكميات غير الصالحة (`quantity <= 0`) قبل الحفظ.
- **موافقة قبل الحفظ (`Inline Buttons + FSM`):** عرض ملخص واضح مع زري **تأكيد وحفظ** أو **إلغاء** باستخدام `FSMContext`.
- **تخزين محلي مجاني (`SQLite`):** حفظ الطلبات المؤكدة داخل قاعدة بيانات محلية `orders.db`.
- **إشعار قناة الطلبات الخاصة (`ORDERS_CHAT_ID`):** إرسال بطاقة طلب نظيفة ومنسقة لفريق المتجر بعيداً عن المحادثات الخاصة.
- **أمر إدارة محمي (`/orders`):** عرض أحدث 10 طلبات لصاحب المتجر فقط (`ADMIN_ID`).
- **واجهة `FastAPI` و`Webhook` محمية (`api.py`):**
  - `GET /` — مسار فحص مفتوح (`health check`).
  - `GET /orders` — جلب الطلبات بصيغة `JSON` (محمي بـ `X-API-Key`).
  - `POST /webhook/order` — استقبال طلبات خارجية (مثل `n8n` أو متجر إلكتروني) والتحقق منها عبر `OrderData` وحفظها في نفس قاعدة `orders.db` بحالة `201 Created` (محمي بـ `X-API-Key`).
  - توثيق تفاعلي تلقائي مع زر **Authorize** عبر `/docs` (`Swagger UI`).
- **إدارة آمنة للأسرار:** عزل جميع المفاتيح داخل `.env` مع ملف نموذجي `.env.example` و`.gitignore`، ومقارنة آمنة لمفتاح الـ API باستخدام `secrets.compare_digest`.

## 🛠️ التقنيات المستخدمة (Tech Stack)
- **Python 3.12**
- **aiogram v3** (`Long Polling`, `Routers`, `FSM`, `Inline Keyboards`)
- **FastAPI** + **Uvicorn** (`REST API`, `Webhook`, `APIKeyHeader`, `Swagger /docs`)
- **Google Gemini API** (`httpx` async REST client)
- **Pydantic v2**
- **SQLite** (`sqlite3`)
- **python-dotenv**

## 📁 هيكلية المشروع (Project Structure)
```text
├── config.py                  # قراءة والتحقق من متغيرات البوت السرية
├── main.py                    # نقطة تشغيل البوت وربط الـ Routers
├── api.py                     # واجهة FastAPI و Webhook محمية بـ X-API-Key
├── schemas.py                 # نموذج التحقق من بيانات الطلب (Pydantic)
├── database/db.py             # إنشاء جدول الطلبات ودوال الحفظ والعرض والتعديل
├── services/ai_extractor.py   # الاتصال بـ Gemini API واستخراج JSON
├── keyboards/menus.py         # أزرار التأكيد والإلغاء (Inline)
├── handlers/
│   ├── start.py               # الترحيب (/start)
│   ├── orders.py              # تحليل الطلب، التأكيد/الإلغاء، وإشعار القناة
│   └── admin.py               # أمر /orders المحمي لصاحب المتجر
├── assets/                    # لقطات شاشة العرض التوضيحي
├── .env.example               # نموذج المتغيرات المطلوبة
└── requirements.txt           # المكتبات المعتمدة
```

## 🚀 طريقة التشغيل محلياً (Quick Start)
```bash
git clone https://github.com/YazanAdra/ai-order-telegram-bot.git
cd ai-order-telegram-bot

python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

انسخ ملف `.env.example` إلى `.env` وأضف القيم الحقيقية:
```env
BOT_TOKEN=your_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
ADMIN_ID=123456789
ORDERS_CHAT_ID=-100XXXXXXXXXX
API_KEY=your_api_key_here
```

شغّل البوت:
```bash
python main.py
```

شغّل واجهة `FastAPI` (تعمل مستقلة عن البوت وتشارك نفس قاعدة `orders.db`):
```bash
uvicorn api:app --reload
```
ثم افتح `http://127.0.0.1:8000/docs` واضغط **Authorize** لإدخال قيمة `API_KEY` واختبار `GET /orders` و`POST /webhook/order`.

## 🎥 العرض التوضيحي (Demo)

### 1) تجربة العميل + استخراج الطلب بالذكاء الاصطناعي
رفض ذكي للرسائل الناقصة، ثم استخراج منظّم من رسالة عامية مع أزرار التأكيد/الإلغاء قبل الحفظ:

![تجربة العميل واستخراج الطلب](assets/01-customer-ai-flow.jpg)

### 2) إشعار قناة إدارة الطلبات الخاصة
وصول بطاقة طلب نظيفة ومرتبة إلى قناة التاجر فور التأكيد (مع إخفاء المعرّفات الخاصة):

![قناة إدارة الطلبات الخاصة](assets/02-merchant-channel.jpg)

### 3) عرض الإدارة `/orders` وتكامل `FastAPI` + `SQLite`
يعرض آخر الطلبات المحفوظة — لاحظ ظهور الطلب **`#4`** المُرسل عبر `POST /webhook/order` بجانب طلبات تلغرام **`#5`–`#7`** في نفس قاعدة البيانات:

![عرض الإدارة /orders](assets/03-admin-orders.jpg)

### 4) حماية الصلاحيات (`ADMIN_ID`)
رفض الوصول لأمر `/orders` تلقائياً لأي مستخدم غير صاحب المتجر:

![حماية صلاحيات ADMIN_ID](assets/04-admin-access-denied.jpg)

## 🗺️ خارطة التطوير القادمة (Roadmap)
- [x] إضافة `FastAPI` (`POST /webhook/order` و `GET /orders` محمية بـ `X-API-Key` + `Swagger /docs`)
- [ ] حفظ `customer_chat_id` (اختياري) + أزرار تحديث حالة الطلب مباشرةً من القناة (`جديد` ← `قيد التجهيز` ← `في الطريق` ← `تم التسليم`) + إشعار تلقائي للعميل وأمر `/track`
- [ ] تصدير الطلبات إلى ملف `CSV / Excel`