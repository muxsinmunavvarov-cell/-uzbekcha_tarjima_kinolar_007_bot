const TelegramBot = require('node-telegram-bot-api');

const token = "8255581841:AAHRF2XzbOhRiLU-KEm4POMOcUoQsO5W-wk";

const bot = new TelegramBot(token, { polling: true });

// 📌 4 ta kanal (link bilan)
const channels = [
  { name: "📢 Kanal 1", url: "https://t.me/+wyWZk_j6S3c2MGNi" },
  { name: "📢 Kanal 2", url: "https://t.me/+9C2RFk9k7doyMWMy" },
  { name: "📢 Kanal 3", url: "https://t.me/+zot9xcnV8441NGM6" },
  { name: "📢 Kanal 4", url: "https://t.me/+0nVPj-ZQQ3E1MzM6" }
];

// /start
bot.onText(/\/start/, (msg) => {
  const chatId = msg.chat.id;

  const buttons = {
    reply_markup: {
      inline_keyboard: [
        ...channels.map(ch => [
          { text: ch.name, url: ch.url }
        ]),
        [{ text: "✅ Tekshirish", callback_data: "check" }]
      ]
    }
  };

  bot.sendMessage(
    chatId,
    "❗ Botdan foydalanish uchun quyidagi kanallarga obuna bo‘ling:",
    buttons
  );
});

// Tekshirish tugmasi
bot.on("callback_query", async (query) => {
  const chatId = query.message.chat.id;
  const userId = query.from.id;

  bot.answerCallbackQuery(query.id);

  bot.sendMessage(chatId, "⏳ Tekshirilmoqda...");

  let notJoined = [];

  for (let ch of channels) {
    try {
      const member = await bot.getChatMember(ch.url.replace("https://t.me/", "@"), userId);

      if (member.status === "left" || member.status === "kicked") {
        notJoined.push(ch.name);
      }
    } catch (e) {
      notJoined.push(ch.name);
    }
  }

  if (notJoined.length > 0) {
    bot.sendMessage(chatId, "❌ Hali hamma kanallarga obuna bo‘lmagansiz!");
  } else {
    bot.sendMessage(chatId, "✅ Tabriklayman! Siz kirishingiz mumkin.");
  }
});