# hasanaci.com — blog yayın talimatı

Bu klasör sitede yayınlanmaz (GitHub Pages `_` ile başlayan klasörleri sunmaz).

## Kurallar (Fizyoterapist Hasan Acı)

- 8 Aralık 2026'dan itibaren: yayındaki yazılarla aynı yapıda ve aşağıdaki kurallara uygun yazılar
  Hasan Bey'in ayrıca onayı beklenmeden yayınlanabilir. Yapıdan ya da kurallardan sapan bir yazı
  (yeni bölüm türü, farklı içerik türü, emin olunamayan tıbbi bilgi) onay için bekletilir.
  Yazılar Claude Doc'ta da tutulur: https://claude.ai/artifact/R8ybhirFePsQ5YqCxpBY33
- Onaya bekletilen taslak bu depoya konmaz (depo herkese açık).
- Evde fizyoterapi / ev ziyareti hizmeti ve hizmet bölgesi yazılmaz (evde yapılacak egzersiz programı serbest).
- Unvan her yerde "Fizyoterapist". "Fizik tedavi uzmanı" ya da "fizik tedavi kliniği" asla yazılmaz.
- Tanı koyulmaz; "Tanıyı hekiminiz koyar; fizyoterapi onun planına göre..." vurgusu bulunur.
- Seans sayısı, süre, sonuç ya da iyileşme vaadi yok; ilaç, enjeksiyon, ameliyat önerisi yok; hasta yorumu yok.
- Her yazıda "Ne zaman vakit kaybetmeden hekime başvurmalı?" bölümü olur.

## Yazıyı yayınlama

1. Depoyu klonlayın: `git clone https://github.com/fizyoedessa/fizyoedessa.github.io`
2. Yazının metnini (Doc'taki son hâliyle) `_yazilar/<adres>.md` olarak kaydedin. Biçim:

   ```
   ---
   baslik: Başlık
   adres: url-adi
   aciklama: Google'da görünecek kısa açıklama
   tarih: YYYY-AA-GG   (yayın günü)
   kaynak: Kaynağın adı | https://...   (her kaynak ayrı satır; sayfası açılıp kontrol edilmiş güvenilir kaynaklar)
   bolge: Boyun
   ---
   Gövde (markdown; ## ara başlıklar). Sondaki uyarı notu ve "Kaynaklar" listesi derleyici tarafından eklenir.
   Hasan Bey yazılarda "Randevu" bölümü ve Google açıklamasının sonuna isim cümlesi istemiyor.
   ```

3. Depo kökünde: `pip install markdown` (gerekirse) ve `python3 _arac/blog.py`
4. Değişen dosyaları GitHub web yükleme sayfasıyla (Claude in Chrome, hesap: fizyoedessa) gönderin:
   - kök: `index.html`, `sitemap.xml`, `llms.txt` → https://github.com/fizyoedessa/fizyoedessa.github.io/upload/main
   - `blog/index.html` → .../upload/main/blog
   - `blog/<adres>/index.html` → .../upload/main/blog/<adres>
   - `_yazilar/<adres>.md` → .../upload/main/_yazilar
5. Birkaç dakika sonra https://hasanaci.com/blog/<adres>/ adresini kontrol edin.

## Ana sayfa

Ana sayfa `index.html` doğrudan düzenlenir; blog derleyicisi yalnızca `<!--blog-bas-->…<!--blog-son-->` arasını ve menüdeki Blog bağlantısını yönetir.
