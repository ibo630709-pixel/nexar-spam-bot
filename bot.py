import telebot
import requests
import time
from threading import Thread

# --- SENİN BİLGİLERİN ---
API_TOKEN = '8640497857:AAG-Z2n7bmCngriMviDw4xHa8x-PG2dmyMQ'
API_URL = "https://nexar-spam-api.vercel.app/api/freefire" # Senin verdiğin yeni API

bot = telebot.TeleBot(API_TOKEN)

# --- OTOMATİK SPAM MOTORU ---
def auto_attack(uid, message):
    # Senin API yapına uygun URL (Region EU olarak sabitlendi)
    target_url = f"{API_URL}?region=eu&uid={uid}"
    
    bot.reply_to(message, f"🎯 Saldırı Emri Verildi!\n👤 UID: {uid}\n🌍 Bölge: EU (Avrupa)\n\n🛡️ *Sistem arka planda otomatik olarak vuruş yapıyor...*")
    
    # 7/24 hostingde botun donmaması için 200'lük döngülerle çalışır
    success = 0
    fail = 0
    
    for i in range(200):
        try:
            response = requests.get(target_url, timeout=10)
            if response.status_code == 200:
                success += 1
            else:
                fail += 1
            # Sunucuyu yormamak için çok kısa bir ara
            time.sleep(0.05)
        except:
            fail += 1
            continue
            
    bot.send_message(message.chat.id, f"✅ İşlem Tamamlandı!\n👤 UID: {uid}\n📊 Başarılı: {success}\n⚠️ Hatalı: {fail}")

# --- BOT KOMUTLARI ---
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "🚀 Nexar-Spam V2 Bulut Sistemi Aktif!\n\n"
        "Artık telefonun kapalı olsa bile botun çalışır.\n\n"
        "Kullanım: /spam UID yazman yeterli.\n"
        "Örnek: /spam 12345678"
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['spam'])
def handle_spam(message):
    try:
        args = message.text.split()
        if len(args) < 2:
            bot.reply_to(message, "❌ Lütfen bir UID gir! Örnek: /spam 12345678")
            return

        uid = args[1]

        # Arka planda (Thread) saldırıyı başlat ki bot donmasın
        Thread(target=auto_attack, args=(uid, message)).start()

    except Exception as e:
        bot.reply_to(message, "⚠️ Bir hata oluştu, tekrar dene.")

# Botu Sürekli Açık Tut (7/24)
print("--- Nexar Spam Bot 7/24 Bulutta Aktif Edildi ---")
bot.infinity_polling()
