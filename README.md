# Tutulma · Taş Kâğıt Makas

**Dört maskeli rakip, dört arena ve üç oyun modu.** Yeşim zırhlı el solda, senin kontrolünde. Taş makası kırar, kâğıt taşı sarar, makas kâğıdı keser. Beraberlikte kimse puan almaz. Rakip hamlesini sen seçim yapmadan önce belirler. Maçtan sonra **Turları incele** ile tahminini görebilirsin.

![Tutulma ana menüsü](ekran/menu.jpg)

## Çalıştırma

### Tek tıkla (önerilen)

Klasörü yazma iznin olan bir yere çıkar, sonra:

- **Windows:** `Oyunu Baslat.bat` dosyasına çift tıkla. Başlatıcı Python’u kendisi bulur. Python yoksa kurmak için izin ister (Windows’un `winget` aracıyla). Pygame eksikse ilk açılışta oyun klasörüne kurar. Ardından oyunu komut penceresi olmadan açar. İnternetten indirilen dosyalarda Windows ilk seferde “Windows bilgisayarınızı korudu” uyarısı gösterebilir; **Ek bilgi → Yine de çalıştır** de.
- **macOS:** `Oyunu Baslat.command` dosyasına çift tıkla. Dosya zip’ten çıktıysa önce bir kez terminalde `chmod +x "Oyunu Baslat.command"` çalıştırman gerekebilir.

### Terminalden

`oyun.py` bulunan klasörde terminal aç. Python 3.10 veya üzeri ve pip ile çalıştır.

```sh
python oyun.py
```

Windows’ta Python’un komutu `py` ise `py oyun.py`, macOS veya Linux’ta `python3` ise `python3 oyun.py` kullanabilirsin. Pencere boyutunu fareyle değiştirebilirsin.

**İnternet yalnızca eksik bağımlılığı indirmek için gerekir.** Başlatıcı önce Pygame’i yerelde arar. Bulamazsa pip ile `requirements.txt` içindeki **pygame-ce 2.5.8** paketini `.paketler/` altına kurup oyunu açar. Bu dizin işletim sistemi ve Python sürümüne göre ayrılır. Oyun döngüsünde ağ bağlantısı, reklam, telemetri, çevrim içi hesap veya API anahtarı yoktur. Görseller, yazı tipleri ve müzik ZIP’in içindedir.

- **İlk açılış da çevrimdışı olacaksa** uyumlu pygame-ce sürümünün kurulu olduğu bir Python ortamı kullan. Arşive kurulum paketi eklenmedi.
- Kurulum başarısızsa `python --version` ve `python -m pip --version` ile aynı ortamı kontrol et. Uygun bir sanal ortamda `python -m pip install -r requirements.txt` ile ayrıca kurabilirsin. Klasik pygame ile pygame-ce aynı `pygame` adını kullandığı için temiz bir ortam tercih et.
- Ses aygıtı yoksa oyun sessiz açılır. Çizimler ve sesler önceden üretilmiştir. Oyuncunun Blender, FFmpeg veya bir yapay zekâ aracı kurması gerekmez.

## İlk maç

**Hızlı Maç** seçip bir maskeye tıkla. **1** taş, **2** kâğıt, **3** makas oynar. Eller üç vuruştan sonra açılır. Normalde üç puana ilk ulaşan kazanır. İlk kez oynuyorsan ana menüde **F1** ile açılan alıştırmada ekranda belirtilen hamleyi yenen hamleyi dene. Alıştırma profilini etkilemez.

![Kuzgun ile göl arenasında düello](ekran/mac.jpg)

| Mod | Amaç | Kaydedilen sonuç |
| --- | --- | --- |
| Hızlı Maç | Dilediğin maskeyi seç. Ayarlardan 1, 3 veya 5 puan belirle. | Düello sayısı, galibiyetler ve rakibe karşı alınan galibiyetler |
| Turnuva | Kıvılcım, Kuzgun, Kızıl Han ve Günhan’ı sırayla üçer puanlık düellolarda yen. | Yenilince aynı duraktan devam edersin. Son galibiyet kupa verir ve yeni turnuvayı ilk duraktan başlatır. |
| Yıldırım | Üç canla olabildiğince çok puan topla. Her yenilgi veya zaman aşımı bir can götürür. | Koşu sayısı ve en yüksek puan ayrı tutulur. |

Yıldırım’da her üç puanda bir sonraki rakibe geçersin. Dokuz puandan sonra Günhan’la devam edersin. Seçim süresi 5 saniyeden başlar, puan başına 0,32 saniye azalır ve 1,6 saniyenin altına inmez. Sayaç yalnızca seçim sırasında işler. Beraberlik can götürmez. Bütün modlarda beraberlik ve yenilgi galibiyet serisini keser.

| Kontrol | İşlev |
| --- | --- |
| Fare, sol tık | Üzerine gelerek odaklan, tıklayarak seç. |
| Yön tuşları, Tab, Shift + Tab | Menüde dolaş. Ayarlarda yukarı ve aşağı satır, sol ve sağ değer değiştirir. |
| Enter veya boşluk | Onayla. Açılan sonucu erken geçmek için tıklayabilirsin. |
| 1 – 4 | Hızlı maç ekranında rakip seç. |
| 1 – 3 | Maçta veya alıştırmada taş, kâğıt, makas seç. |
| Esc | Maçı duraklat veya sürdür. Alt ekranlarda geri dön. Ana menüde çıkış seçeneklerini aç. |
| M, S, F11 | Sırasıyla müziği, efektleri ve tam ekranı açıp kapat. |
| F1 | Ana menüden alıştırmaya geç. |
| Sol ve sağ | Maç sonundaki incelemede önceki veya sonraki tura bak. |

Pencere odağını kaybedince maç durur. **Mola → Ayarlar** üzerinden sesi, hareketi ve sarsıntıyı değiştirebilirsin. Hareketi kapatınca parçacıklar, kamera kayması ve sarsıntı durur. Hızlı animasyon, Yıldırım’daki karar süresini kısaltmaz.

## Rakibin hamlesi nasıl seçiliyor?

![Maskeler ve oyun tarzları](ekran/maskeler.jpg)

Her maçta hafıza sıfırlanır. Bir rakip yalnızca biten turlardaki geçerli oyuncu seçimlerini kullanır. Yıldırım’da rakip değişse de o koşunun geçmişi korunur. Bir tahmin için en az iki seçim gerekir. Eşit ağırlıktaki seçenekler kura ile ayrılır.

| Rakip | Karar yöntemi | Tahminini kullanma olasılığı |
| --- | --- | --- |
| Kıvılcım · Acemi | Her seferinde üç hamleden birini eşit olasılıkla seçer. | Tahmin yapmaz. |
| Kuzgun · Analist | Son altı seçiminde en sık kullandığın hamleyi arar. | %65 |
| Kızıl Han · Usta | Son hareketinin daha önceki örneklerinden sonra ne yaptığına bakar. Örnek bulamazsa sıklığa döner. | %85 |
| Günhan · Bilge | Tekrar, son altıdaki sıklık ve son bir ya da iki hamleyi izleyen seçimler için ayrı oylar hesaplar. | %94 |

Tablodaki yüzdeler **tahmine göre oynama** ihtimalidir. Kazanma ihtimali, tahminin ne kadar doğru olduğuna bağlıdır. Rakip tahmini kullandığında onu yenen hamleyi seçer. Kalan durumlarda kura çeker.

**Örnek.** Geçmiş `[Taş, Makas, Taş]` ise Kuzgun iki kez oynandığı için taş bekler. Kızıl Han ilk taşın ardından makas geldiğini görür ve makas bekler. İkisi de tahminini kullanırsa Kuzgun kâğıt, Kızıl Han taş oynar.

Günhan en fazla 18 seçime bakar. Dört yöntemi, geçmişin her adımında yalnızca o adımdan önceki bilgilerle sınar. Bir yöntem gerçekleşen hamleye ne kadar pay verdiyse ağırlığı o kadar artar. Örneğin gerçekleşen hamleye tam pay vermek ağırlığı 2 artırır, hiç pay vermemek 1 azaltır. Sonra her yöntemin oyunu ağırlığıyla çarpar. Bu işlemler `bilge_tahmini()` içinde görülebilir.

**Turları incele** ekranı, iki elin arasındaki işaretle sonucun yönünü gösterir. Solda sen varsın. `>` galibiyet, `<` yenilgi, `=` beraberliktir. Özet en fazla altı tur gösterir. İncelemede bütün turların önceden kaydedilen kararlarını okuyabilirsin.

![Bir tahminin maçtan sonra incelenmesi](ekran/inceleme.jpg)

## Ustalık ve kayıt

Tamamlanan karşılaşma 5 deneyim puanı (XP), aldığın her puan 6 XP, düello galibiyeti 15 XP, kupa 60 XP ve ilk kez açılan her başarım 20 XP kazandırır. Örneğin 3–0 biten ilk maçta üç başarım da açılırsa toplam `5 + 3 × 6 + 15 + 3 × 20 = 98 XP` alırsın.

Yedi unvanın eşikleri 0, 100, 250, 500, 850, 1300 ve 2000 XP’dir. **Ustalık** ekranı sekiz başarımın koşullarını gösterir. İkinci ve dördüncü başarımlar safir ve ametist vuruş ışıklarını açar. Ayarlardan seçilen renk yalnızca görünümü değiştirir.

`kayit.json` oyun klasöründe oluşur. Profil, son tamamlanan turnuva aşamasına bağlı sonraki durak ve ayarlar korunur. Yarım kalan maçlar ve tur ayrıntıları diske yazılmaz. Eski sürümden gelen uyumlu kayıt alanları korunur. Program önce `kayit.tmp` yazar, yazma tamamlanınca eski dosyayı değiştirir. Yazma izni yoksa uyarı verir. Sıfırlamak için oyun kapalıyken kayıt dosyasını başka bir klasöre taşıyabilirsin.

## Kodun derste anlatılması

İlk olarak [kurallar.py](kurallar.py) dosyasını aç. Kural bir sözlükte saklanır.

```python
YENER = {"Taş": "Makas", "Kâğıt": "Taş", "Makas": "Kâğıt"}

def tur_sonucu(oyuncu, bilgisayar):
    """Galibiyette 1, beraberlikte 0, yenilgide -1 döndürür."""
    if oyuncu == bilgisayar:
        return 0
    if YENER[oyuncu] == bilgisayar:
        return 1
    return -1
```

`tur_sonucu("Taş", "Makas")` çağrısında iki hamle farklıdır. `YENER["Taş"]` değeri `"Makas"` olduğundan sonuç 1 olur. Sonuç −1 olduğunda rakibin puanı artar. Oyuncunun mevcut puanı korunur.

Bir turu şu sırayla takip edebilirsin.

1. `Mac.__init__()` iki puanı sıfırlar. `hazirla()`, bilgisayarın hamlesini, tahminini ve tahmini kullanıp kullanmadığını saklar. `self` o sırada üzerinde işlem yapılan nesnedir.
2. `arena.baslat()` tuş ve fare olaylarını okur. İki giriş de `Oyun.sec()` metoduna gider. Oyuncunun seçimi kilitlenir ve evre `sec` durumundan `say` durumuna geçer.
3. `Oyun.guncelle()` geçen saniyeleri toplar. Üç vuruş ve açılma hareketi tamamlanınca `Oyun.ac()`, `Mac.oyna()` metodunu çağırır.
4. `Mac.turu_isle()`, `("Taş", "Makas", 1)` gibi bir kaydı `turlar` listesine, rakibin gerekçesini `kararlar` listesine ekler. Puan ve seri güncellenir. Maç sürüyorsa sonraki hamle hemen hazırlanır.
5. `ekranlar.ciz()` güncel ekranı çizer. Darbede eller normal hızda 78 milisaniye sabit kalır. Döngü olayları okumayı sürdürür. Hedef saniyede 60 karedir.
6. Maç bitmişse `odullendir()` son puan anında çalışır. Sonuç ekranını erken geçmek veya incelemeden dönmek ikinci kez ödül vermez.

## Dosyalar

| Yol | Sorumluluk |
| --- | --- |
| [oyun.py](oyun.py), [requirements.txt](requirements.txt) | Başlatıcı ve çalışma bağımlılığı |
| [kurallar.py](kurallar.py) | Hamleler, üç modun maç kuralları, skor, süre ve rakiplerin kararları. Pygame kullanmaz. |
| [ilerleme.py](ilerleme.py) | Kayıt, turnuva durakları, XP, unvanlar ve başarımlar. Pygame kullanmaz. |
| [arena.py](arena.py) | Olay döngüsü, zamanlama, geçişler, ayarlar, pencere ve fare koordinatları |
| [ekranlar.py](ekranlar.py), [duello.py](duello.py) | Menüler, maç, puanlar, konuşmalar, sonuç ve tur incelemesi |
| [cizim.py](cizim.py), [simgeler.py](simgeler.py), [sahne.py](sahne.py) | Tipografi, ortak çizim araçları, simgeler, ışık, el hareketleri ve parçacıklar |
| [ses.py](ses.py) | Eşzamanlı müzik katmanları ve stereo efekt kanalları |
| [test_kurallar.py](test_kurallar.py), [test_ilerleme.py](test_ilerleme.py) | Pygame’den bağımsız otomatik testler |
| [arayuz_sinavi.py](arayuz_sinavi.py) | Sanal ekran, ses, klavye ve fareyle bütünleşik sınama |
| `veri/resim/`, `veri/el/` | Kapak, maskeler, dört arena, kupa ve 26 saydam el karesi |
| `veri/ses/`, `veri/yazi/` | 3 OGG müzik katmanı, 26 WAV ses ve yazı tipleriyle lisansları |
| `ekran/`, [TASARIM.md](TASARIM.md) | Oyundan alınan görüntüler, ilk eleştiri ve yapılan değişiklikler |

## Sınamalar

```sh
python -m unittest -v
```

24 otomatik test pencere açmadan ve Pygame gerektirmeden çalışır. Dokuz eşleşme, beraberlik, seri, geçersiz hamle, maç bitişi, hilesiz karar, dört rakip, zaman aşımı, ödüller, kayıt bozulması ve tekrar ödül almama sınanır.

```sh
python arayuz_sinavi.py
```

İkinci komut pygame-ce kullanır. Sanal görüntü ve ses aygıtlarıyla düğmeleri çalıştırır, turnuvayı tamamlar, Yıldırım’da süreyi tüketir, tam ekranı ve sessiz açılışı dener. Test kaydı geçici dizindedir. Ses aygıtı arızası bilinçli olarak canlandırıldığı için son aşamada sessiz çalışma mesajı görülmesi normaldir.

## Yapay zekâ nasıl kullanıldı?

Bu sürüm, verilen Python ve pygame-ce projesinden geliştirildi. OpenAI Codex kaynak kodunu ve ilk 11 testi inceledi, oyun ve test kodunu genişletti, ekranları çalıştırıp karşılaştırdı ve hata ayıkladı. Kapak, maskeler, arenalar ve kupa için OpenAI’ın görsel üretim aracı kullanıldı. Eklemli eller Blender’da kodla modellendi ve önceden çizildi. Müzik ile sesler sayısal sentezle üretildi. Bu depoda çalıştırılabilir oyun kaynakları ile kullanıma hazır medya dosyaları bulunur.

Maç içindeki “yapay zekâ” bu bölümde açıklanan geliştirme araçlarından bağımsızdır. Rakipler Python’daki sayım, ağırlıklandırma ve rastgele seçim işlemlerini kullanır. Oyun çalışırken bir dil modeli çağrılmaz.

## Kaynaklar ve lisanslar

- **Özgün görsel ve sesler** — `veri/resim/`, `veri/el/` ve `veri/ses/` bu sürüm için üretildi. Bu dosyalar için [Creative Commons Atıf 4.0 Uluslararası](https://creativecommons.org/licenses/by/4.0/deed.tr) lisansı seçildi. Önerilen atıf “Tutulma · Taş Kâğıt Makas, özgün oyun görselleri ve sesleri, CC BY 4.0” şeklindedir. Değişiklik yaptıysan belirt. Simge ve parçacık çizimleri proje koduyla oluşturulur. `ekran/` oyunun kendi görüntüleridir.
- **Barlow ve Barlow Condensed** — [Barlow Project Authors](https://github.com/jpt/barlow), 2017. Paketteki Bold, SemiBold ve Condensed Bold dosyaları [SIL Open Font License 1.1](veri/yazi/OFL.txt) kapsamındadır.
- **Tutulma Bold** — [Cinzel](https://github.com/google/fonts/tree/main/ofl/cinzel) ailesinden, Cinzel Project Authors, 2020. 700 ağırlığı sabitlendi ve küçük “i” harfine Türkçede ayırt edilebilmesi için nokta eklendi. Türevin adı değiştirildi. Kaynak ve türev [SIL Open Font License 1.1](veri/yazi/OFL-Cinzel.txt) kapsamındadır.
- **[pygame-ce 2.5.8](https://pypi.org/project/pygame-ce/2.5.8/)** — LGPL 2.1. Pip ile ayrı kurulur. Kurulum dosyası, sanal ortam, kişisel kayıt ve araç önbellekleri arşivde yoktur.

![Dördüncü rakipten sonraki kupa ekranı](ekran/kupa.jpg)
