
BOT_TOKEN = "8255581841:AAHRF2XzbOhRiLU-KEm4POMOcUoQsO5W-wk"
# ↑ O'zingizning tokeningizni qoying

CHANNELS = [
    {
        "name": "🎬 1-Kanal",
        "link": "https://t.me/+wyWZk_j6S3c2MGNi",
        "chat_id": -3682399239  # Kanal ID
    },
    # ... qolgan 3 ta kanal ham shunday
      {
        "name": "🎬 2-Kanal",
        "link": "https://t.me/+9C2RFk9k7doyMWMy",
        "chat_id": -3917279566  # Kanal ID
    },
     {
        "name": "🎬 3-Kanal",
        "link": "https://t.me/+zot9xcnV8441NGM6",
        "chat_id": -3872504851  # Kanal ID
    },
     {
        "name": "🎬 4-Kanal",
        "link": "https://t.me/+0nVPj-ZQQ3E1MzM6",
        "chat_id": -3881143182  # Kanal ID
    },
]


-

## 4-QADAM: Botni kanalga admin qilish (MUHIM!)
Bot a'zolikni tekshirishi uchun **har bir kanalda bot ADMIN bo'lishi kerak**:
1. Har bir yopiq kanalga kiring
2. Kanal sozlamalari → Adminlar → Admin qo'shish
3. Botingizni qidiring va qo'shing
4. "A'zolarni ko'rish" ruxsati bo'lsa yetarli

-

## 5-QADAM: Internetda 24/7 ishlatish (Railway - BEPUL)

### Railway.app orqali (Eng oson):
1. https://railway.app ga boring
2. GitHub bilan ro'yxatdan o'ting
3. "New Project" → "Deploy from GitHub repo"
4. fayllarni GitHub ga yuklang
5. Environment Variables ga: 
6. Deploy tugmasini bosing — TAYYOR! 24/7 ishlaydi!

### Render.com orqali (Muqobil):
1. https://render.com ga boring
2. GitHub bilan kirng
3. New → Web Service
4. Start Command: 
5. Bepul plan tanlang

-

## ✅ TEST QILISH
1. Botingizga /start yuboring
2. 4 ta kanal tugmasi chiqishi kerak
3. Kanalga a'zo bo'ling → Tekshirish bosing → Tasdiqlash xabari chiqishi kerak

-

## ❓ Muammolar

**"Bot admin emas" xatosi:**
→ Botni har bir kanalga admin qiling

**"Kanal topilmadi" xatosi:**
→ Chat ID to'g'riligini tekshiring (-100 bilan boshlanishi kerak)

**Bot javob bermayapti:**
→ Token to'g'riligini tekshiring