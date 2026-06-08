# 🎬 O'zbekcha Tarjima Kinolar Bot

Telegram bot o'zbekcha tarjima qilingan kinolar uchun kanal a'zolarligini tekshiradigan bot.

## 🚀 Tez Setup

### 1️⃣ Mahalliy O'rnatish (Lokal)

```bash
# 1. Repozitoriyani klonlang
git clone https://github.com/muxsinmunavvarov-cell/-uzbekcha_tarjima_kinolar_007_bot.git
cd -uzbekcha_tarjima_kinolar_007_bot

# 2. Virtual environment yaratish
python -m venv venv

# 3. Virtual environmentni aktivlashtirish
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Dependencies o'natish
pip install -r requirements.txt

# 5. .env fayli yaratish
cp .env.example .env
# .env da BOT_TOKEN ni o'zingizning token bilan almashtiring

# 6. Botni ishga tushirish
python bot.py
```

### 2️⃣ Railway.app orqali Deployment (24/7)

**Eng oson usul!**

1. https://railway.app ga boring
2. GitHub bilan ro'yxatdan o'ting
3. "New Project" → "Deploy from GitHub repo"
4. `muxsinmunavvarov-cell/-uzbekcha_tarjima_kinolar_007_bot` repozitoriyani tanlang
5. Railway panelida **Variables** bo'limiga kiring
6. `BOT_TOKEN` ni qo'shing va o'zingizning token bilan to'ldiring:
   ```
   BOT_TOKEN = 8255581841:AAHRF2XzbOhRiLU-KEm4POMOcUoQsO5W-wk
   ```
7. **Deploy** tugmasini bosing
8. ✅ Tayyor! Bot 24/7 ishlaydi!

### 3️⃣ Render.com orqali Deployment (Muqobil)

1. https://render.com ga boring
2. GitHub bilan kiring
3. "New +" → "Web Service"
4. Repozitoriyani tanlang
5. **Environment** → **Add Environment Variable**:
   ```
   BOT_TOKEN = your_token_here
   ```
6. **Start Command** da qolgan bo'lsa, o'chiring - railway.toml ishlatiladi
7. Deploy qiling

## ⚙️ Bot Sozlash

### 4-QADAM: Botni Kanalga Admin Qilish (MUHIM!)

Bot a'zolikni tekshirishi uchun **har bir kanalda bot ADMIN bo'lishi kerak**:

1. Har bir yopiq kanalga kiring (siz admin bo'lgan)
2. **Kanal Sozlamalari** → **Adminlar** → **Admin Qo'shish**
3. Botingizni qidiring (`@bot_username`) va qo'shing
4. **"A'zolarni ko'rish"** ruxsati berilsa yetarli

⚠️ **MUHIM**: `chat_id` `-100` bilan boshlanishi kerak (avtomatik qo'shiladi)

## ✅ Test Qilish

1. Botga `/start` yuboring
2. 4 ta kanal tugmasi chiqishi kerak
3. Barcha kanallarga obuna bo'ling
4. **✅ Tekshirish** tugmasini bosing
5. "✅ Tabriklayman!" xabari chiqishi kerak

## ❓ Muammolar va Yechimi

| Muammo | Yechim |
|--------|--------|
| "❌ Xatolik" | Bot har bir kanalda **ADMIN** bo'lishini tekshiring |
| "Bot javob bermayapti" | BOT_TOKEN to'g'riligini tekshiring |
| "Kanal topilmadi" | `chat_id` to'g'riligini tekshiring (negative number bo'lishi kerak) |
| Bot ishlamayapti | Railway/Render loglarini tekshiring |

## 📁 Fayl Struktura

```
-uzbekcha_tarjima_kinolar_007_bot/
├── bot.py              # Asosiy bot kodi
├── requirements.txt    # Python dependencies
├── railway.toml        # Railway.app konfiguratsiyasi
├── .env.example        # Environment variables shablon
└── README.md          # Bu fayl
```

## 🔒 Security

- **Hech qachon BOT_TOKEN ni GitHub ga komit qilmang!**
- `BOT_TOKEN` faqat `.env` yoki Railway/Render Environment Variables da saqlanishi kerak
- `.env` fayl `.gitignore` da bo'lishi kerak

## 📚 Bot Commands

| Command | Tavsif |
|---------|--------|
| `/start` | Botni ishga tushirish va kanallarga obuna bo'lish |

## 🤝 Muammolar yoki Taklif?

GitHub Issues bo'limida muammo yoki taklifni qo'shing.

## 📄 Litsenziya

MIT License

---

**O'zbekcha Tarjima Kinolar Bot** ❤️
