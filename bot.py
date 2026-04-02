from telegram import Bot
import asyncio
import datetime
import random

TOKEN = "8252001608:AAH3fRAhbwWCzdfiMesJO_UNia8FbfkdHX0"
CHAT_ID = "-1003735822708"

# ⏰ Nhắc ca
reminder_times = {
    "13:20": "13:30",
    "14:20": "14:30",
    "15:20": "15:30",
    "18:50": "19:00",
    "19:50": "20:00",
    "20:50": "21:00"
}

# 🌅 Buổi sáng
morning_time = "08:00"

# 🖼️ ẢNH BUỔI SÁNG
morning_images = [
    "https://sf-static.upanhlaylink.com/img/image_20260402ed130ec3cffdc909ef647ef66d45293d.jpg",
    "https://i.imgur.com/8Km9tLL.jpeg"
]

# 🎬 GIF NHẮC CA
reminder_gifs = [
    "https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif",
    "https://media.giphy.com/media/3o7aD2saalBwwftBIY/giphy.gif"
]

# 💬 Nội dung
morning_messages = [
    "🌅 Chào buổi sáng anh em!\n🔥 Hôm nay target phải nổ!",
    "☀️ Dậy chưa? KPI không đợi ai đâu 😏",
    "🚀 Ngày mới = cơ hội mới, chiến thôi!"
]

reminder_messages = [
    "⏰ @{all} 10 phút nữa lên ca {time}!",
    "🔥 @{all} vào vị trí! {time} bắt đầu!",
    "🚨 @{all} chuẩn bị chiến ca {time}!"
]

async def scheduler():
    bot = Bot(token=TOKEN)
    sent_today = set()

    print("✅ Bot PRO đang chạy...")

    while True:
        now = datetime.datetime.now().strftime("%H:%M")

        # 🌅 BUỔI SÁNG (GỬI ẢNH)
        if now == morning_time and "morning" not in sent_today:
            img = random.choice(morning_images)
            msg = random.choice(morning_messages)

            await bot.send_photo(
                chat_id=CHAT_ID,
                photo=img,
                caption=msg
            )

            sent_today.add("morning")

        # ⏰ NHẮC CA (GỬI GIF + TAG)
        if now in reminder_times and now not in sent_today:
            ca_time = reminder_times[now]
            gif = random.choice(reminder_gifs)
            msg = random.choice(reminder_messages).format(
                time=ca_time,
                all="all"
            )

            await bot.send_animation(
                chat_id=CHAT_ID,
                animation=gif,
                caption=msg
            )

            sent_today.add(now)

        if now == "00:00":
            sent_today.clear()

        await asyncio.sleep(30)

asyncio.run(scheduler())