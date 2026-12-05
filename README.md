# Gökhan & Yağız: 3D Macera

Android için WebView tabanlı 3B oyun. Oyunun tamamı `www/game.html` içinde (three.js ile). `www/index.html` küçük bir başlatıcıdır:
internetten indirilmiş daha yeni bir sürüm varsa onu, yoksa telefondaki `game.html`'i açar.

## Sürüm 14 yenilikleri
- Lobide önce karakter (Arena/Robo savaşçısı ya da tişört + şapka) seçilir, sonra HAZIRIM tuşu açılır.
- Telefonlar sürümlerini birbirine bildirir: eski sürümdeki telefon kurucuda "⚠️ ESKİ SÜRÜM" diye görünür,
  misafir eskiyse kendini güncellemeye başlar. Arka planda açık kalan uygulama öne gelince güncellemeyi uygular.

## Sürüm 13 yenilikleri
- **Bütün oyunlar bağlı herkesle:** Yılan Arenası, Macera/Serbest Maden, Futbol (Kupa, takım kapışması: Mavi vs Yeşil) ve Yarış
  artık o an bağlı olan tüm telefonlarla (6 kişiye kadar) oynanır. Oyun ortasında bağlanan kişi madende ve futbolda hemen katılır.
- **Hazır lobisi:** kurucu bir oyun seçince (veya Arena/Robo seçim ekranını açınca) diğer telefonlarda otomatik seçim ekranı açılır;
  herkes karakterini seçip 👍 HAZIRIM der. Kurucu kimin hazır olduğunu görür, herkes hazır olunca başlatır.

## Sürüm 12 yenilikleri
- **Çok oyunculu:** bir telefon oyunu kurar, 5 telefona kadar katılabilir.
- **Misafir lobisi:** bağlanan kişi beklerken Arena ve Robo karakterini seçer, kuran telefona "oyun iste" gönderir.
- **Yıldız Arena online:** herkes kendi savaşçısıyla; 3 kişiye kadar aynı takım, daha fazlası takımlara bölünür.
- **Robo Dönüşüm online + 4 kahraman:** Şimşek, Kaplan, Kaya Kamyon, Gece Kuşu; birlikte şehri kurtarın.
- **Kontrol ayarları:** joystick hassasiyeti, ölü bölge, joystick ve tuş boyutu, titreşim (deneme alanıyla).
- **Sesli anlatım:** oyun içindeki 🔊 tuşuyla istediğin an aç/kapa (ayar hatırlanır).
- **Otomatik güncelleme:** uygulama açılınca `www/version.json` dosyasına bakar; `main` dalındaki sürüm daha
  yeniyse `game.html`'i indirip bir sonraki açılışta onu kullanır. Ayarlar > 🔄 Güncellemeleri denetle.

### İnternetten güncelleme yayınlamak
1. `www/game.html` içinde `APP_VER` sayısını artır (ör. 13).
2. `www/version.json` içindeki `"v"` değerini aynı sayı yap.
3. `main` dalına gönder. Telefonlar uygulamayı açınca yeni sürümü indirir.
Yeni APK yalnızca Android tarafı (izinler, simge vb.) değişirse gerekir; o zaman `version.json`'a `"apk":13` ekle.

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
python3 tools/build_apk.py 14 14.0
```
Çıktı: `build/3DMacera_v14.apk`. Başlatıcıdaki `BUILTIN` sayısını da APK sürümüyle aynı yapın. İmza anahtarı (`gokhanyagiz.p12` + `keystore-sifre.txt`) depoya
eklenmez; aynı anahtarı saklayın, yoksa sonraki sürümler eski uygulamanın üstüne kurulamaz.
