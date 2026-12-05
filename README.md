# Gökhan & Yağız: 3D Macera

Android için WebView tabanlı 3B oyun. Oyunun tamamı `www/index.html` içinde (three.js ile).

## Sürüm 11 yenilikleri
- **Açılış ekranı:** resim artık tamamen ve uzaktan görünüyor (bulanık arka plan + tam resim).
- **Kontroller:** sol yarıya dokununca açılan kayan joystick, daha hassas ölü bölge, etiketli büyük tuşlar, titreşim.
- **Futbol:** ayrı ⚽ ŞUT, 👟 PAS ve ⚡ KOŞ tuşları; tek oyuncuda pas veren robot takım arkadaşı; daha geniş kale.
  Koşarken şut çekince topun geri yapışması hatası düzeltildi (gol atmak zordu).
- **Yıldız Arena:** 5 savaşçı (Kıvılcım, Tank Kaya, Kartal, Bomba Bora, Şifa Su), 3 mod
  (Kristal Kapışması, Yıldız Avı, Hayatta Kal), 4 harita; sürükle-nişan al / dokun-otomatik ateş, süper tuşu,
  yeni duvar/çalı grafikleri, hasar sayıları.
- **Robo Dönüşüm (yeni mod):** arabaya dönüşen robot. Robotken ateş et, arabayken hızlan ve çarp;
  4 dalga Kara Dron ve sonunda Dev Kara Robot.

## APK oluşturma
```
python3 tools/build_apk.py 11 11.0
```
Çıktı: `build/3DMacera_v11.apk`. İmza anahtarı (`gokhanyagiz.p12` + `keystore-sifre.txt`) depoya
eklenmez; aynı anahtarı saklayın, yoksa sonraki sürümler eski uygulamanın üstüne kurulamaz.
