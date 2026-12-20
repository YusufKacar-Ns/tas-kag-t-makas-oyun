"""Yeni kurallar, hilesiz karar, kayıt ve ödül testleri."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ilerleme import ESIKLER, iz_siniri, kaydet, kayit_oku, odullendir, rutbe, yeni_profil
from kurallar import HAMLELER, RAKIPLER, YENER, Mac, cevap_bul, tahmin_et, takip_edenler


def oynat(mac, sonuclar):
    """Hazır rakip hamlesine göre istenen tur sonuçlarını üretir."""
    for istek in sonuclar:
        hazir = mac.bilgisayar
        secim = {1: cevap_bul(hazir), 0: hazir, -1: YENER[hazir]}
        mac.oyna(secim[istek])
    return mac


class YeniKurallar(unittest.TestCase):
    """Farklı uzunluk ve tempolardaki kararları sınar."""

    def test_her_tur_once_secer(self):
        """Dört zorlukta da önceki kararın aynen uygulandığını sınar."""
        for rakip in RAKIPLER:
            mac = Mac(rakip, 5)
            for hamle in HAMLELER:
                hazir = mac.bilgisayar
                mac.oyna(hamle)
                self.assertEqual(mac.turlar[-1][1], hazir)

    def test_bilge(self):
        """İkili diziyi ve tekrarı öğrenen Bilge'yi sınar."""
        dizi = list(HAMLELER) * 5
        self.assertEqual(takip_edenler(dizi, 2), ["Taş"] * 4)
        self.assertEqual(tahmin_et("Bilge", dizi), "Taş")
        self.assertEqual(tahmin_et("Bilge", ["Makas"] * 8), "Makas")

    def test_hedefler(self):
        """Tek, üç ve beş puanlık maçları denetler."""
        for sayi in (1, 3, 5):
            mac = oynat(Mac("Analist", sayi), [1] * 7)
            self.assertEqual(len(mac.turlar), sayi)
            self.assertIsNone(mac.sure_siniri())
            self.assertIsNone(mac.sure_doldu())
        with self.assertRaises(ValueError):
            Mac("Analist", 0)

    def test_sure_ve_can(self):
        """Beraberliğin can almadığını ve zaman aşımının tahmine girmediğini sınar."""
        mac = Mac("Acemi", yildirim=True)
        oynat(mac, [0, 1, -1])
        self.assertEqual(mac.sure_doldu(), -1)
        self.assertFalse(mac.bitti())
        self.assertNotIn(None, mac.gecmis)
        mac.sure_doldu()
        self.assertTrue(mac.bitti())
        self.assertIsNone(mac.sure_doldu())
        self.assertEqual(mac.rakip_puani, 3)

    def test_yildirim_zorluk(self):
        """Her üç puanda rakibi, sürenin alt sınırını ve rekoru denetler."""
        mac = Mac("Acemi", yildirim=True)
        for ad in RAKIPLER:
            self.assertEqual(mac.rakip, ad)
            oynat(mac, [1] * 3)
        self.assertEqual(mac.sure_siniri(), 1.6)
        veri = yeni_profil()
        odul = odullendir(veri, oynat(mac, [-1] * 3))
        self.assertTrue(odul["rekor"])
        self.assertEqual((veri["rekor"], veri["mac"], veri["kosu"]), (12, 0, 1))
        self.assertIn(7, veri["basarim"])


class ProfilTestleri(unittest.TestCase):
    """İlerlemeyi ve kayıt hatalarına karşı davranışı denetler."""

    def test_turnuva(self):
        """Turnuvada yenilgi aşamayı silmez, son zafer kupayı bir kez verir."""
        veri = yeni_profil()
        for i, ad in enumerate(RAKIPLER):
            odullendir(veri, oynat(Mac(ad), [-1] * 3), True)
            self.assertEqual(veri["asama"], i)
            mac = oynat(Mac(ad), [1] * 3)
            odullendir(veri, mac, True)
            self.assertIsNone(odullendir(veri, mac, True))
        self.assertEqual((veri["kupa"], veri["asama"], veri["mac"]), (1, 0, 8))
        self.assertEqual(veri["yenilen"], [1] * 4)
        self.assertIn(5, veri["basarim"])
        self.assertEqual(iz_siniri(veri), 2)

    def test_basari_bir_kez(self):
        """Geri dönüşü ve başarımın tekrarlanmadığını doğrular."""
        veri = yeni_profil()
        self.assertIsNone(odullendir(veri, Mac("Acemi")))
        for i in range(2):
            mac = oynat(Mac("Usta"), [-1, 0, -1, 1, 1, 1])
            yeni = odullendir(veri, mac)["yeni"]
            self.assertEqual(yeni, [0, 1, 3] if i == 0 else [])
        self.assertEqual(veri["xp"], 2 * 38 + 60)
        self.assertEqual(yeni_profil()["basarim"], [])

    def test_rutbe(self):
        """Rütbe sınırlarının iki tarafını ve son rütbeyi sınar."""
        for i, esik in enumerate(ESIKLER[1:], 1):
            self.assertEqual(rutbe(esik - 1), i - 1)
            self.assertEqual(rutbe(esik), i)
        self.assertEqual(rutbe(999999), len(ESIKLER) - 1)

    def test_kayit(self):
        """Bozuk metni, eski kaydı, geçersiz alanları ve geri okumayı dener."""
        with tempfile.TemporaryDirectory() as dizin:
            yol = Path(dizin) / "kayit.json"
            self.assertEqual(kayit_oku(yol), yeni_profil())
            yol.write_bytes(b"\xff")
            self.assertEqual(kayit_oku(yol), yeni_profil())
            eski = {
                "mac": 8,
                "ses": False,
                "kupa": -2,
                "asama": 4,
                "hedef": 2,
                "muzik_duzeyi": True,
                "basarim": [5, 5, [], 9],
                "yenilen": [0, 1],
            }
            yol.write_text(json.dumps(eski))
            veri = kayit_oku(yol)
            self.assertEqual((veri["mac"], veri["ses"], veri["basarim"]), (8, False, [5]))
            for ad in ("asama", "hedef", "kupa", "muzik_duzeyi", "yenilen"):
                self.assertEqual(veri[ad], yeni_profil()[ad])
            self.assertTrue(kaydet(veri, yol))
            self.assertEqual(kayit_oku(yol), veri)
            with patch.object(Path, "replace", side_effect=OSError):
                self.assertFalse(kaydet(yeni_profil(), yol))
            self.assertEqual(kayit_oku(yol), veri)


class KararTestleri(unittest.TestCase):
    """İnceleme ekranına verilen tahminlerin doğruluğunu denetler."""

    def test_gerekce_onceden_belirlenir(self):
        """Oyuncunun üçüncü seçimi ikinci tur sonunda verilen kararı değiştiremez."""
        with patch("kurallar.random.random", return_value=0):
            mac = Mac("Analist", 5)
            mac.oyna("Taş")
            mac.oyna("Taş")
            self.assertEqual(mac.bilgisayar, "Kâğıt")
            mac.oyna("Makas")
        self.assertEqual(mac.kararlar[-1], ("Analist", "Taş", True))
        self.assertEqual(mac.turlar[-1], ("Makas", "Kâğıt", 1))

    def test_tahmin_yokken(self):
        """Rastgele oynayış ile tahminin kullanılmasını ayırır."""
        for ad in RAKIPLER:
            mac = Mac(ad, 5)
            with patch("kurallar.random.random", return_value=0.99):
                for _ in range(4):
                    mac.oyna("Taş")
            self.assertTrue(all(not k[2] for k in mac.kararlar))
            self.assertIsNone(mac.kararlar[0][1])

    def test_sure_asimi_gecmisi(self):
        """Seçilmeyen bir hamlenin sonraki tahmini etkilemediğini denetler."""
        mac = oynat(Mac("Acemi", yildirim=True), [1, 1, 1])
        once = mac.gecmis.copy()
        mac.sure_doldu()
        self.assertEqual(once, mac.gecmis)
        self.assertEqual(mac.kararlar[-1][0], "Analist")
        self.assertIsNone(mac.turlar[-1][0])

    def test_hedef_tekte_kupa_yok(self):
        """Hızlı maçın turnuva ilerlemesine karışmadığını sınar."""
        veri = yeni_profil()
        veri["asama"] = 2
        mac = oynat(Mac("Bilge", 1), [1])
        odullendir(veri, mac)
        self.assertNotIn(2, veri["basarim"])
        self.assertEqual((veri["asama"], veri["kupa"]), (2, 0))
