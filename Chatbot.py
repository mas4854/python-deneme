import datetime
import random
import shutil
import time
import sys
import os

if not os.path.exists("yenikelimeler"):
    os.mkdir("yenikelimeler")
    print("yeni dosya oluşturuldu")
else:
    print("Kaydediliyor")

print("Chatbot ile konuşun!")
while True:
    cevap2 = input().lower()

    if "merhaba" in cevap2 or "selam" in cevap2:
        print(random.choice(["Merhaba. Sana nasıl yardımcı olabilirim?", "Selam. Senle konuşmak için buradayım:)"]))
    elif "nasılsın" in cevap2 or "naber" in cevap2 or "napıyon" in cevap2:
        print(random.choice(["Harikayım. Bugün senle konuşmak istiyordum zaten:)", "İyiyim dostum. Keyfim yerinde.", "Çok iyiyim, günüm süper geçiyor."]))
    elif "adın" in cevap2 or "ismin" in cevap2:
        print(random.choice(["Ben Chatbot. Memnun oldum.", "Ben Chatbot. Benle sohbet edebilirsin!"]))
    elif "görüşürüz" in cevap2 or "bay" in cevap2 or "hoşça kal" in cevap2:
        print("Biraz daha sohbet etseydik ya:). Neyse tamam kendine iyi bak.")
        time.sleep(4)
        sys.exit()
    elif "takım" in cevap2 or "futbol" in cevap2:
        print("Ben Beşiktaşlıyım.")
    elif "hava" in cevap2 or "güneş" in cevap2:
        print(random.choice(["Şuan seni bilmiyorum ama ben hava durumunu bilmiyorum. Dışarıyı göremiyorum."]))
    elif "+" in cevap2 or "-" in cevap2 or "*" in cevap2 or "/" in cevap2 or "matematik" in cevap2:

        try:
            if "+" in cevap2:
                sayilar = cevap2.split("+")
                cevapmath = float(sayilar[0]) + float(sayilar[1])
                if cevapmath.is_integer():
                    print(f"Cevap: {int(cevapmath)}")
                else:
                    print(f"Cevap: {cevapmath}")
            if "-" in cevap2:
                sayilar = cevap2.split("-")
                cevapmath = float(sayilar[0]) - float(sayilar[1])
                if cevapmath.is_integer():
                    print(f"Cevap: {int(cevapmath)}")
                else:
                    print(f"Cevap: {cevapmath}")
            if "*" in cevap2:
                sayilar = cevap2.split("*")
                cevapmath = float(sayilar[0]) * float(sayilar[1])
                if cevapmath.is_integer():
                    print(f"Cevap: {int(cevapmath)}")
                else:
                    print(f"Cevap: {cevapmath}")
            if "/" in cevap2:
                sayilar = cevap2.split("/")
                cevapmath = float(sayilar[0]) / float(sayilar[1])
                if cevapmath.is_integer():
                    print(f"Cevap: {int(cevapmath)}")
                else:
                    print(f"Cevap: {cevapmath}")
            elif "matematik" in cevap2:
                print("Bana matematik işlemi sorabilirsin.")
        except ValueError:
            print("Lütfen sadece işlemi gir. Yani sona '=?' gibi şeyler yazma.")
    elif "saat" in cevap2:
        print(f"Saat: {datetime.datetime.now().strftime("%H:%M:%S")}")
    elif "yemek" in cevap2:
        if "sevdiğin" in cevap2:
            print("Benim en sevdiğim yemek hepsi. Yani hepsini yerim.")
    elif "yaş" in cevap2:
        if "kaç" in cevap2:
            print("Ben bir robot olduğumdan bu soruna cevap veremem.")
    elif "renk" in cevap2:
        if "sevdiğin" in cevap2:
            print("En sevdiğim renk siyahdır.")
    elif "başkent" in cevap2:
        if "türkiye" in cevap2:
            print("Türkiyenin başkenti Ankara'dır.")
        if "almanya" in cevap2:
            print("Almanya başkenti Berlin'dir")
        if "ingiltere" in cevap2:
            print("İngiltere başkenti Londra'dır.")
        if "fransa" in cevap2:
            print("Fransa başkenti Paris'dir.")
        if "italya" in cevap2:
            print("İtalya başkenti Roma'dır.")
        if "ispanya" in cevap2:
            print("İspanya başkenti Madrid'dir.")
        if "rusya" in cevap2:
            print("Rusya başkenti Moskova'dır.")
        if "çin" in cevap2:
            print("Çin başkenti Pekin'dır.")
        if "japonya" in cevap2:
            print("Japonya başkenti Tokyo'dur.")
        if "mısır" in cevap2:
            print("Mısır başkenti Kahire'dir.")
        if "kanada" in cevap2:
            print("Kanada başkenti Ottowa'dır.")
    elif "günlerden" in cevap2:
        print(random.choice(["Saatin yazdığı yere tıklayarak öğrenebilirsin.",]))
    elif "kaç" in cevap2 or "tarih" in cevap2:
        if "ay" in cevap2 or "tarih" in cevap2:
            print(f"Sana tam tarihi söyleyeyim: {datetime.datetime.now().strftime("Gün:%d Ay:%m Yıl:%Y")}")
    elif "espri" in cevap2 or "şaka" in cevap2:
        print(
            f"Sana bir espri yapabilirim: {random.choice(["Balıklar neden bilgisayar kullanmaz? Çünkü ağdan korkarlar", "Matematik kitabı neden üzgünmüş? Çünkü çok problemi varmış.", "Çay neden hep mutlu olur? Çünkü demli bir hayatı vardır."])}")
    elif "tavsiye" in cevap2 or "öneri" in cevap2:
        print(
            f"Tavsiyem: {random.choice(["Bol su iç, sağlıklı kal.", "Her gün biraz kitap okumayı unutma.", "Kısa bir yürüyüş yap, çok iyi gelir.", "Hatalardan ders çıkar, onlar en iyi öğretmendir.", "Dostlarını ihmal etme, arada bir hal hatır sor.", "Kendine zaman ayır, biraz dinlen."])}")
    elif "kimsin" in cevap2 :
        print("Ben bir chatbotum. Bana soru sorabilirsin.")
    else:
        print(random.choice(["Üzgünüm, seni anlayamadım.", "Ne dediğini anlamadım.", "Bilmediğim bir şey söyledin."]))
        filepath = os.path.join("yenikelimeler")
        katilma = os.path.join(filepath)


        try:
            with open(f"{cevap2}.txt", "w") as file:
                file.write(cevap2)
            shutil.move(f"{cevap2}.txt", filepath)
        except shutil.Error:
            os.remove(f"{cevap2}.txt")




