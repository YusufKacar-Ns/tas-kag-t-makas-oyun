"""Sadece Python ile çalıştırılabilen kural testleri."""

import unittest
from unittest import mock

from kurallar import HAMLELER, RAKIPLER, YENER, Mac, cevap_bul, hamle_sec, tahmin_et, tur_sonucu


class KuralTestleri(unittest.TestCase):
    """Tur sonucunu, puanlamayı ve rakiplerin tahminlerini denetler."""

    def test_dokuz_eslesme(self):
        """Üç hamlenin tüm eşleşmelerini beklenen sonuçlarla karşılaştırır."""
        sonuclar = [[0, -1, 1], [1, 0, -1], [-1, 1, 0]]
        for satir, oyuncu in enumerate(HAMLELER):
            for sutun, rakip in enumerate(HAMLELER):
                self.assertEqual(tur_sonucu(oyuncu, rakip), sonuclar[satir][sutun])

    def test_beraberlik_ve_bitis(self):
        """Beraberlikte puan verilmediğini ve maç bitince skorun donduğunu sınar."""
        mac = Mac(RAKIPLER[0])
        for hamle in ["Taş", "Kâğıt", "Makas", "Makas", "Taş", "Taş", "Kâğıt"]:
            mac.bilgisayar = "Makas"
            mac.oyna(hamle)
        self.assertEqual((mac.oyuncu_puani, mac.rakip_puani), (3, 1))
        self.assertEqual(mac.en_iyi_seri, 2)
        self.assertEqual(len(mac.turlar), 6)

    def test_rakip_kazanabilir(self):
        """Bilgisayar üç puan aldığında da maçın bittiğini doğrular."""
        mac = Mac("Usta")
        for sira in range(3):
            mac.bilgisayar = "Kâğıt"
            mac.oyna("Taş")
        self.assertTrue(mac.bitti())
        self.assertEqual(mac.rakip_puani, 3)

    def test_tahminler(self):
        """Sıklık ve sıra tahminlerinin farklı davranabildiğini gösterir."""
        gecmis = ["Makas", "Makas", "Taş", "Kâğıt", "Makas", "Taş"]
        self.assertIsNone(tahmin_et("Acemi", gecmis))
        self.assertEqual(tahmin_et("Analist", gecmis), "Makas")
        self.assertEqual(tahmin_et("Usta", gecmis), "Kâğıt")

    def test_cevap_bul_tahmini_yener(self):
        """cevap_bul her hamle için onu yenen hamleyi döndürmeli."""
        for hamle in HAMLELER:
            self.assertEqual(YENER[cevap_bul(hamle)], hamle)

    def test_az_gecmiste_tahmin_yok(self):
        """İki hamleden az geçmişle hiçbir rakip tahmin yapmaz."""
        for rakip in RAKIPLER:
            self.assertIsNone(tahmin_et(rakip, []))
            self.assertIsNone(tahmin_et(rakip, ["Taş"]))

    def test_usta_sirayi_yakalar(self):
        """Taştan sonra hep kâğıt oynayan oyuncuda Usta kâğıt bekler."""
        gecmis = ["Taş", "Kâğıt", "Taş", "Kâğıt", "Taş"]
        self.assertEqual(tahmin_et("Usta", gecmis), "Kâğıt")

    def test_usta_tahmine_gore_oynar(self):
        """Rastgele sayı düşük gelince Usta tahmini yenen hamleyi seçer."""
        gecmis = ["Taş", "Kâğıt", "Taş", "Kâğıt", "Taş"]
        with mock.patch("kurallar.random.random", return_value=0):
            self.assertEqual(hamle_sec("Usta", gecmis), "Makas")

    def test_bilgisayar_once_secer(self):
        """Bilgisayarın hamlesi oyuncu oynamadan önce hazırdır (hile yok)."""
        mac = Mac("Usta")
        self.assertIn(mac.bilgisayar, HAMLELER)
        hazir = mac.bilgisayar
        sonuc = mac.oyna("Taş")
        self.assertEqual(mac.turlar[0][1], hazir)
        self.assertEqual(sonuc, tur_sonucu("Taş", hazir))

    def test_gecersiz_ve_bitmis_macta_puan_degismez(self):
        """Geçersiz hamle ve bitmiş maçtaki hamle hiçbir şeyi değiştirmez."""
        mac = Mac("Acemi")
        self.assertIsNone(mac.oyna("Kertenkele"))
        self.assertEqual(mac.turlar, [])
        for _ in range(3):
            mac.bilgisayar = "Makas"
            mac.oyna("Taş")
        self.assertIsNone(mac.oyna("Taş"))
        self.assertEqual((mac.oyuncu_puani, len(mac.turlar)), (3, 3))

    def test_beraberlik_seriyi_keser(self):
        """Arka arkaya galibiyetten sonra beraberlik seriyi sıfırlar."""
        mac = Mac("Acemi")
        for hamle, bilgisayar in [("Taş", "Makas"), ("Taş", "Makas"), ("Taş", "Taş")]:
            mac.bilgisayar = bilgisayar
            mac.oyna(hamle)
        self.assertEqual((mac.seri, mac.en_iyi_seri), (0, 2))


if __name__ == "__main__":
    unittest.main()
