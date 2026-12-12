Programlamaya Giriş dersi için hazırlanmış, bilgisayara karşı terminalde oynanan bir Python oyunu. Her turda bilgisayar rastgele bir hamle yapar. Tur kazananı bir puan alır, beraberlikte skor aynı kalır. İlk üç galibiyete ulaşan oyunu kazanır.
Çalıştırma
Python 3 kurulu bir bilgisayarda terminali tas_kagit_makas.py dosyasının bulunduğu klasörde açın. macOS veya Linux'ta şu komutu kullanın.
python3 tas_kagit_makas.py
Windows'ta şu komutu kullanın.
py tas_kagit_makas.py
Terminalinizde Python python komutuyla açılıyorsa aynı dosyayı python tas_kagit_makas.py ile çalıştırabilirsiniz.
Oynanış
1 ile taş, 2 ile kâğıt, 3 ile makas seçin. Oyun sırasında 0 ile çıkabilirsiniz.
Taş makası, makas kâğıdı, kâğıt taşı yener. İki hamle aynıysa tur berabere biter.
Geçersiz bir girişte oyun yeniden seçim ister. Geçerli her turun sonunda güncel skor gösterilir.
Kodun çalışma mantığı
oyna() oyuncudan hamle alır ve random.choice() ile bilgisayarın hamlesini seçer.
tur_sonucu() önce iki hamlenin eşitliğini kontrol eder. Hamleler farklıysa KURALLAR sözlüğünden oyuncunun hamlesinin hangi hamleyi yendiğine bakar.
oyna() kazanan tarafın puanını artırır. Taraflardan biri üç puana ulaşınca while döngüsü sona erer.
Yapay zekâ kullanımı
ChatGPT (Codex), oyun akışını belirlemek, Python kodunu ve README'yi hazırlamak, ardından dokuz hamle eşleşmesini ve terminaldeki oyun akışını test etmek için kullanıldı. Örneğin beraberlikte skorun aynı kaldığı ve geçersiz girişte programın tekrar hamle istediği kontrol edildi.
Kısa sunum demosu
Önce 9 girip geçersiz seçim mesajını gösterin. Ardından geçerli bir hamle yapıp tur sonucunu ve skoru okuyun. Maç tamamlandığında tur_sonucu() fonksiyonunda kazananı hangi koşulun belirlediğini ve while döngüsünün neden sona erdiğini açıklayın.
