# hasanaci.com — blog yayın talimatı

Bu klasör sitede yayınlanmaz (GitHub Pages `_` ile başlayan klasörleri sunmaz).

## Kurallar (Fizyoterapist Hasan Acı)

- Hiçbir yeni yazı Hasan Bey'in açık onayı olmadan yayınlanmaz. Taslaklar Claude Doc'ta tutulur:
  https://claude.ai/artifact/R8ybhirFePsQ5YqCxpBY33 ("Blog taslakları (onay bekliyor)").
- Onaylanmamış taslak bu depoya konmaz (depo herkese açık).
- Evde fizyoterapi / ev ziyareti hizmeti ve hizmet bölgesi yazılmaz (evde yapılacak egzersiz programı serbest).
- Unvan her yerde "Fizyoterapist". "Fizik tedavi uzmanı" ya da "fizik tedavi kliniği" asla yazılmaz.
- Tanı koyulmaz; "Tanıyı hekiminiz koyar; fizyoterapi onun planına göre..." vurgusu bulunur.
- Seans sayısı, süre, sonuç ya da iyileşme vaadi yok; ilaç, enjeksiyon, ameliyat önerisi yok; hasta yorumu yok.
- Her yazıda "Ne zaman vakit kaybetmeden hekime başvurmalı?" bölümü olur.

## Onaylanan yazıyı yayınlama

1. Depoyu klonlayın: `git clone https://github.com/fizyoedessa/fizyoedessa.github.io`
2. Onaylanan metni (Doc'taki son hâliyle) `_yazilar/<adres>.md` olarak kaydedin. Biçim:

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
6. Bing'e (dolayısıyla ChatGPT/Copilot aramalarına) hemen bildirmek için tarayıcıda şu adresi açın (IndexNow):
   `https://www.bing.com/indexnow?url=https://hasanaci.com/blog/<adres>/&key=ae59eb78d27ebe53fd593867cf752b86`
   (anahtar dosyası sitenin kökünde: /ae59eb78d27ebe53fd593867cf752b86.txt — silmeyin)

## Ana sayfa

Ana sayfa `index.html` doğrudan düzenlenir; blog derleyicisi yalnızca `<!--blog-bas-->…<!--blog-son-->` arasını ve menüdeki Blog bağlantısını yönetir.
