# AI Order & CRM Telegram Bot (`v1.0.0`)

بوت تلغرام ذكي لتنظيم طلبات متاجر السوشال ميديا: يحوّل رسائل العملاء العشوائية (بالعربية أو الإنجليزية) تلقائياً إلى بيانات طلب منظّمة باستخدام **Google Gemini API**، ويتحقق منها عبر **Pydantic**، ويحفظها في **SQLite**، ويرسل بطاقة طلب مرتبة إلى قناة إدارة خاصة.

A Telegram bot for social media stores that extracts structured order data from free-form Arabic/English messages using **Google Gemini API**, validates it with **Pydantic**, stores it in **SQLite**, and notifies a private Telegram channel.

---

## ✨ الميزات الحالية (MVP `v1.0.0`)
- **استخراج ذكي للطلبات (`AI Extraction`):** فهم الرسائل الطبيعية وتحويلها إلى `JSON` (الاسم، المنتج، الكمية، العنوان، نوع الطلب) عبر `Gemini REST API` (`gemini-3.5-flash-lite`) باستخدام `httpx`.
- **تحقق صارم من البيانات (`Pydantic`):** رفض الطلبات الناقصة أو الكميات غير الصالحة (`quantity <= 0`) قبل الحفظ.
- **موافقة قبل الحفظ (`Inline Buttons + FSM`):** عرض ملخص واضح مع زري **تأكيد وحفظ** أو **إلغاء** باستخدام `FSMContext`.
- **تخزين محلي مجاني (`SQLite`):** حفظ الطلبات المؤكدة داخل قاعدة بيانات محلية `orders.db`.
- **إشعار قناة الطلبات الخاصة (`ORDERS_CHAT_ID`):** إرسال بطاقة طلب نظيفة ومنسقة لفريق المتجر بعيداً عن المحادثات الخاصة.
- **أمر إدارة محمي (`/orders`):** عرض أحدث 10 طلبات لصاحب المتجر فقط (`ADMIN_ID`).
- **إدارة آمنة للأسرار:** عزل جميع المفاتيح داخل `.env` مع ملف نموذجي `.env.example` و `.gitignore`.

## 🛠️ التقنيات المستخدمة (Tech Stack)
- **Python 3.12**
- **aiogram v3** (`Long Polling`, `Routers`, `FSM`, `Inline Keyboards`)
- **Google Gemini API** (`httpx` async REST client)
- **Pydantic v2**
- **SQLite** (`sqlite3`)
- **python-dotenv**

## 📁 هيكلية المشروع (Project Structure)
```text
├── config.py                  # قراءة والتحقق من المتغيرات السرية
├── main.py                    # نقطة تشغيل البوت وربط الـ Routers
├── schemas.py                 # نموذج التحقق من بيانات الطلب (Pydantic)
├── database/db.py             # إنشاء جدول الطلبات ودوال الحفظ والعرض والتعديل
├── services/ai_extractor.py   # الاتصال بـ Gemini API واستخراج JSON
├── keyboards/menus.py         # أزرار التأكيد والإلغاء (Inline)
├── handlers/
│   ├── start.py               # الترحيب (/start)
│   ├── orders.py              # تحليل الطلب، التأكيد/الإلغاء، وإشعار القناة
│   └── admin.py               # أمر /orders المحمي لصاحب المتجر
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
```

شغّل البوت:
```bash
python main.py
```

## 🎥 العرض التوضيحي (Demo)
> *(أضف هنا قريباً لقطات شاشة من البوت والقناة الخاصة + رابط فيديو قصير 1–2 دقيقة)*

## 🗺️ خارطة التطوير القادمة (Roadmap)
- [ ] أزرار تغيير حالة الطلب مباشرةً من القناة (`جديد` ← `قيد التجهيز` ← `تم التسليم`)
- [ ] إضافة `FastAPI` (`POST /webhook/order` و `GET /orders` + `Swagger /docs`)
- [ ] تصدير الطلبات إلى ملف `CSV / Excel`