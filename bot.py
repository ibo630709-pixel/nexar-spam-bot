import telebot
import requests
import time
from threading import Thread

# --- BİLGİLER ---
API_TOKEN = '8640497857:AAG-Z2n7bmCngriMviDw4xHa8x-PG2dmyMQ'
API_BASE_URL = "https://nexar-spam-api.vercel.app" 

bot = telebot.TeleBot(API_TOKEN)

def auto_attack(uid, message):
    # API Link formatını tam senin verdiğin gibi ayarladım
    target_url = f"{API_BASE_URL}/?region=eu&uid={uid}"
    
    bot.reply_to(message, f"🎯 Saldırı Başladı!\n👤 UID: {uid}\n🚀 *Arka planda seri vuruşlar yapılıyor...*")
    
    # Başarı sayacı
    success_count = 0
    
    # 50 adet istek gönderiyoruz (Arka arkaya)
    for i in range(50):
        try:
            # .json() veya text almayı tamamen iptal ettik (Sessiz mod)
            # Sadece 'istek gönderildi mi?' ona bakıyoruz
            requests.get(target_url, timeout=5)
            success_count += 1
            time.sleep(0.05) 
        except:
            continue
            
    # BİTİŞ MESAJI - Sadece metin gönderiyoruz, JSON dosyası oluşamaz
    bot.send_message(message.chat.id, f"✅ İşlem Tamamlandı!\n👤 UID: {uid}\n📊 Toplam {success_count} deneme yapıldı.")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🔥 Nexar Cloud Spam Aktif!\n\nKullanım: /spam UID yazman yeterli.")

@bot.message_handler(commands=['spam'])
def handle_spam(message):
    try:
        args = message.text.split()
        if len(args) < 2:
            bot.reply_to(message, "❌ UID girmedin!")
            return

        uid = args[1]
        # Thread kullanarak botu dondurmadan arka planda çalıştırıyoruz
        Thread(target=auto_attack, args=(uid, message)).start()

    except Exception as e:
        bot.reply_to(message, "⚠️ Hata!")

print("--- Bot Sessiz Modda Aktif Edildi ---")
bot.infinity_polling()
