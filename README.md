<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:6C5CE7,100:00D2FF&height=250&section=header&text=VantaTyper%20v2.0&fontSize=80&animation=fadeIn&fontAlignY=35&desc=Gelişmiş%20Otomatik%20Yazma%20ve%20Makro%20Aracı&descAlignY=55&descAlign=50&fontColor=FFFFFF" width="100%" />

  **Python tabanlı, Türkçe destekli, yüksek performanslı ve insan doğallığında otomatik yazma yazılımı.**
  
  <br>

  ![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-24292E?style=for-the-badge&logo=python&logoColor=white)
  ![PyAutoGUI](https://img.shields.io/badge/Automation-PyAutoGUI-00C853?style=for-the-badge&logo=robot&logoColor=white)
  ![Windows](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)

  <br><br>
  
  [![İndir - VantaTyper v2.0.0](https://img.shields.io/badge/İndir_-_VantaTyper_v2.0.0.exe-6C5CE7?style=for-the-badge&logo=github&logoColor=white)](https://github.com/tariksnmz58/VantaTyper/releases/latest)
</div>

<br>

## ⚡ Nedir Bu VantaTyper?

**VantaTyper**, bilgisayarınızda uzun metinleri sanki bir insan yazıyormuş gibi (insansı doğallık) otomatik olarak tuşlayan gelişmiş bir Python masaüstü uygulamasıdır. 

Sıradan oto-yazıcılardan farklı olarak **%100 Türkçe karakter desteği** (ş, ğ, ı, İ, ö, ü, ç) sunar ve **Rastgele Gecikme (Natural Typing)** algoritması sayesinde anti-hile veya anti-bot sistemlerini atlatır.

---

## 🚀 Öne Çıkan Özellikler

- 🎭 **İnsansı Doğallık (Human-like Typing):** Her tuş vuruşu arasına milisaniyelik rastgele gecikmeler ekleyerek bot olduğunuzu gizler.
- 🇹🇷 **Kusursuz Türkçe Desteği:** Pynput altyapısı sayesinde Unicode karakterlerde hiçbir hata vermez.
- ⚙️ **3 Farklı Yazma Modu:**
  - **Karakter Modu:** Harf harf yazar (standart ve en güvenli mod).
  - **Kelime Modu:** Kelimeleri bütün olarak hızlıca yapıştırır.
  - **Satır Modu:** Satır satır yazar.
- 🛡️ **FailSafe (Acil Durum Güvenliği):** Yazma işlemi kontrolden çıkarsa klavyeden **ESC tuşuna** basarak veya **Fareyi ekranın sol üst köşesine** çekerek programı anında durdurabilirsiniz.
- 📊 **Gerçek Zamanlı İlerleme:** Canlı karakter sayacı, kelime analizi ve interaktif ilerleme çubuğu.
- ⏸️ **Duraklat / Devam Et:** İşlemi istediğiniz an dondurup sonra kaldığı yerden devam ettirebilirsiniz.

---

## 📸 Arayüz (Premium GUI)

VantaTyper, **CustomTkinter** kullanılarak tasarlanmış modern, şık ve karanlık bir "Dark Mode" arayüze sahiptir. Tüm ayarlar (Hız, Doğallık yüzdesi, Geri sayım) slider'lar ile pürüzsüzce kontrol edilir.

---

## 💾 İndirme & Kullanım (Önerilen)

Hiçbir Python kütüphanesi kurmanıza veya ayar yapmanıza gerek kalmadan VantaTyper'ı tek bir tıklamayla çalıştırabilirsiniz:

1. Sağ taraftaki veya yukarıdaki **[Releases (Sürümler)](https://github.com/tariksnmz58/VantaTyper/releases/latest)** sayfasına gidin.
2. En güncel sürümün altındaki **`VantaTyper.exe`** dosyasına tıklayıp bilgisayarınıza indirin.
3. İndirdiğiniz `.exe` dosyasına çift tıklayarak programı hemen kullanmaya başlayın (Kurulum gerektirmez).

### 📝 Adım Adım Kullanım
- Program açıldığında "Yazılacak Metin" kutusuna yazdırmak istediğiniz yazıyı yapıştırın.
- Kaydırma çubuklarından **Hız** ve **Doğallık** (Rastgele gecikme) seviyesini kendi tercihinize göre ayarlayın.
- **BAŞLAT** butonuna basın. Program size bir geri sayım verecektir.
- Geri sayım bitmeden, metnin yazılmasını istediğiniz alana (Word, Discord, oyun içi sohbet vs.) tıklayın. Süre dolduğunda VantaTyper sizin yerinize mükemmel bir doğallıkla yazmaya başlayacaktır!

---

## 🛠️ Kaynak Kodundan Çalıştırma (Geliştiriciler İçin)

Eğer kodları incelemek, geliştirmek veya projeyi kendiniz derlemek isterseniz:

1. Projeyi bilgisayarınıza indirin veya klonlayın:
```bash
git clone https://github.com/tariksnmz58/VantaTyper.git
cd VantaTyper
```

2. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

3. Uygulamayı başlatın:
```bash
python VantaTyper.py
```

---

## ⚠️ Kullanım Uyarıları & Sorumluluk

> **Uyarı:** Yazma işlemi (Start) başladıktan sonra, program klavyenizi tamamen kontrol eder. Uygulama size geri sayım (sn) verecektir, bu süre içinde metnin yazılmasını istediğiniz pencereye veya metin kutusuna tıklayın.
> Acil durumda işlemi iptal etmek için **ESC** tuşuna basın.

---

<div align="center">
  <p><b>Geliştirici:</b> <a href="https://tariksonmez.com">Tarık Sönmez</a></p>
  <img src="https://capsule-render.vercel.app/api?type=rect&color=6C5CE7&height=4&section=footer" width="100%" />
</div>
