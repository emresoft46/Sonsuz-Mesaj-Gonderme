# 🤖 Python Message Automator

Bu proje, Python programlama dili ve `pyautogui` kütüphanesi kullanılarak geliştirilmiş bir mesaj otomasyon aracıdır. Temel amacı, kullanıcı tarafından belirlenen bir metni, belirli bir süre bekledikten sonra istenilen sayıda otomatik olarak ilgili alana yazıp göndermektir.

## 📌 Projenin Mantığı
Program çalıştırıldığında kullanıcıya aktif pencereyi değiştirmesi için **5 saniyelik** bir süre tanır. Bu süre dolduğunda Python, işletim sistemine sanal klavye sinyalleri göndererek sanki bir insan yazıyormuş gibi metni girer ve `Enter` tuşuna basarak gönderimi tamamlar.

## 🛠️ Kullanılan Teknolojiler
* **Python 3.x:** Ana programlama dili.
* **PyAutoGUI:** Fare ve klavye hareketlerini simüle etmek için kullanılan kütüphane.
* **Time:** İşlemler arası gecikme ve hazırlık süresi sağlamak için kullanılan yerleşik modül.

## 🚀 Kurulum ve Çalıştırma

1. **Gerekli kütüphaneyi yükleyin:**
   ```bash
   pip install pyautogui



2. **Projeyi Kendinize göre özelleştirin**

   **mesaj_gonder("Göndermek istediğiniz mesaj", 50)**
   - burada ki tırnak icinde ki bölüme göndermek istediğiniz mesajı girin
   - virgülden sonra ki kısma da mesajın kaç adet gönderileceğini girin


3. **Projeyi Run edin**
   - projenizi başlattıktan hemen sonra 5 saniye içinde bir mesaj kutusunun içine girin


NOT: Eğer Projeyi durdurmak isterseniz mouse'nuzu ekranın sol üstü köşesine götürünce program otomatik duracaktır
