# İlk değerlendirme ve yapılan değişiklikler

Başlangıç sürümünün okunaklı puanlaması, hamlenin önceden seçilmesi ve klavye desteği korundu. Tasarım kararları, arşivdeki 37 dosyanın ve çalıştırılan ekranların incelenmesinden sonra alındı.

## Görüntü ve oynanış

| İlk sürümde görülen sorun | Tutulma’da yapılan değişiklik |
| --- | --- |
| Ana menü maçın aynı yumruklarını ve aynı şehri kullanıyordu. Başlık ve düğmeler iki ayrı görsel dildeydi. | Menüde tek kahraman ve tutulma, boş kalan solda altın başlık, simgeler, klavye odağı ve kalıcı profil yer alıyor. |
| Düğme değişince yalnızca dolgu rengi değişiyor, sayfalar kesilerek geliyordu. | Odak, köşe işaretleri ve ışıkla da gösteriliyor. Sayfa geçişinde önceki görüntü yavaşça kayboluyor. |
| Rakiplerin tek görsel farkı çizgi sayısıydı. Maçtan sonra rakibin kararı anlaşılamıyordu. | Dört maskenin portreleri, sözleri, ses motifleri, arenaları ve taktikleri var. İnceleme, gerçek tur sırasında saklanan kararı gösteriyor. |
| Kural ekranı yazıdan ibaretti. | Oyuncu rakibin seçimini üç farklı el çizimiyle karşılaştırıp doğru karşılığı deneyebiliyor. |
| Geri sayımda taş, kâğıt ve makas sırayla yazıldığı için seçimin değiştiği sanılabiliyordu. | Kilitlenen hamle altta kalıyor, sayı tutulmanın içinde değişiyor. |
| Her el üç düz pozu aniden değiştiriyordu. Bütün sonuçlar aynı ışık halkasını kullanıyordu. | Her iki zırhın eklemleri ve parmakları Blender’da modellendi. Yumruktan iki farklı açılmaya altışar kare eklendi. Normal hızda 78 ms donmayı geri tepme ve kısa sarsıntı izliyor. Taş parçaları, kâğıt şeritleri ve makasın çapraz izleri ayrı. |
| Tek şehirdeki düz ışık çizgileri mekâna derinlik vermiyordu. | Uçuşan yapraklar ve közler, hareketli ışık ve fareye tepki veren kamera var. Dağ, göl, yanardağ ve gök tapınağı dört ayrı karşılaşmaya ait. |
| Skor rakibin kimliğinden kopuktu. Mola sırasında maç görünmüyordu. | Portreler, puan ve hedef aynı şeritte. Maç puanı uyarısı var. Mola son kareyi koruyor ve ayarlara erişim veriyor. |
| Kazanmak, kaybetmek ve kupayı almak büyük ölçüde aynı yazının rengini değiştiriyordu. | Galibiyet mührü, yenilgi hilali, rekor ve tam ekran kupa tablosu ayrıldı. Altın pulların yörüngesi, artan XP, yeni unvan ve açılan mühürler kutlamanın parçaları. |
| Turnuvaya ara verilemiyordu. Toplam sayaçların ötesinde bir hedef yoktu. | Turnuva durakları diske kaydediliyor. Yıldırım’ın süre ve can yönetimi, sekiz başarım, yedi unvan ve açılan ışık renkleri var. |
| Ses ayarları yalnızca açıp kapatıyordu. Hareket hassasiyeti için seçenek yoktu. | İki ayrı ses düzeyi, sessize alma, hızlı animasyon, hareket azaltma, sarsıntı, tam ekran, hedef ve ışık rengi kaydediliyor. |

![Taşın makası yendiği darbe](ekran/darbe.jpg)

## Ses tasarımı

Eski dokuz kısa efekt tek kanallıydı. Eski müzikte enerji çoğunlukla bas frekanslarında toplanıyordu. Aynı 50 Hz civarındaki açılma darbesiyle müzik birbirini maskeliyordu. Yeni seslerin tümü stereo olarak sentezlendi.

| Önceki dosya | Sorun ve karşılığı |
| --- | --- |
| `gece.ogg` | Maçın önemi müziği değiştirmiyordu. 92 BPM’de 24 ölçülük özgün bestenin `sis`, `savas` ve `doruk` katmanları birlikte başlıyor. Sahne değiştikçe davullar ve hızlı yaylılar kademeli olarak öne çıkıyor. |
| `sec.wav` | Gezinme ve onay aynıydı. Odak, seçim, geri dönüş, mola ve süre uyarısı ayrı sesler aldı. |
| `say.wav` | Aynı darbenin üç kez tekrarı harekete ağırlık katmıyordu. Üç davulun perdesi ve stereo konumu değişiyor. Sonunda savrulma sesi geliyor. |
| `ac.wav` | Bütün hamleler aynı bas darbesiyle açılıyordu. Ortak gövde darbesi, kazanan hamlenin kırılma, hışırtı veya metal kesme sesiyle birleşiyor. |
| `puan.wav` | Arka arkaya puanların farkı yoktu. Oyuncu tarafında yükselen iki ses, seride üç sese çıkıyor. |
| `karsi.wav` | Puanın hangi tarafa gittiği sesten anlaşılamıyordu. Rakip puanı sağa yaslanan, aşağı inen bir motif taşıyor. |
| `esit.wav` | Tek ton gerilimi kesiyordu. Beraberlikte karşılıklı iki kısa tını aynı perdeye dönüyor. |
| `zafer.wav` | Tek kısa anons, ödül sırasını taşımıyordu. Uzun bir karar melodisini yeni başarım sesi tamamlıyor. |
| `yenilgi.wav` | Düşük frekanslar baskındı. İnen telli melodi ve yavaş davullar yenilgiyi duyuruyor. |
| `kupa.wav` | Sıradan zaferle benzer sürede sona eriyordu. Daha geniş ses aralığına yayılan dokuz notalı final, özel kupa sahnesine eşlik ediyor. |

Dört maskenin girişleri ve Yıldırım rekoru da ayrı bestelendi. Sesler aynı kanalda yığılmasın diye müzik, girişler, maç sonu, darbe ve arayüz için farklı kanallar ayrıldı. Darbe ve maç sonu sırasında müzik geçici olarak kısılıyor.

| Yıldırım | Düello sonucu |
| --- | --- |
| ![Yıldırım ve sayaç](ekran/yildirim.jpg) | ![Zafer ve açılanlar](ekran/zafer.jpg) |

## Kontrol yöntemi

- İlk sürümün 11 testi çalıştırıldı. Yeni kurallar, kayıt ve kararlar için 13 test eklendi.
- Sanal SDL ekranında üç mod oynandı. Arayüz, girişler, maç sonu, inceleme, kayıt ve sessiz açılış ayrı sınandı. Görüntüler doğrudan oyun yüzeyinden alındı.
- Sesler dosya ve karışım düzeyinde ölçüldü. Üç döngünün örnek sayısı eşitlendi. Yüksek sesli hızlı geçiş denemesinde görülen tepe kırpılması giderildi.
- Temiz kurulum ve sonraki açılış Linux üzerinde Python 3.12 ve pygame-ce 2.5.8 ile denendi. Windows ve macOS üzerinde, fiziksel monitör veya hoparlörle ayrıca denenmedi.
