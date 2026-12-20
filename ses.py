"""Aynı ölçüde başlayan üç müzik katmanı ve yönlü efektler."""

from pathlib import Path

import pygame

DIZIN = Path(__file__).resolve().parent / "veri" / "ses"


class Sesler:
    """Arka planı, davulları ve gerilim katmanını bağımsız karıştırır."""

    def __init__(self, ayarlar):
        """Ses çıkışı yoksa oyunun sessiz çalışmasına izin verir."""
        self.ayarlar = ayarlar
        self.hazir = False
        self.seviyeler = [0.0, 0.0, 0.0]
        self.kisma = 0
        try:
            pygame.mixer.init(frequency=44100, channels=2, buffer=512)
            pygame.mixer.set_num_channels(24)
            pygame.mixer.set_reserved(11)
            self.efektler = {yol.stem: pygame.mixer.Sound(yol) for yol in DIZIN.glob("*.wav")}
            self.parcalar = [
                pygame.mixer.Sound(DIZIN / (ad + ".ogg")) for ad in ("sis", "savas", "doruk")
            ]
            self.kanallar = [pygame.mixer.Channel(i) for i in range(3)]
            for kanal, parca in zip(self.kanallar, self.parcalar):
                kanal.set_volume(0)
                kanal.play(parca, loops=-1)
            self.hazir = True
        except (pygame.error, OSError):
            pygame.mixer.quit()
            print("Ses çıkışı açılamadı. Oyun sessiz devam ediyor.")

    def cal(self, ad, yon=0, guc=1):
        """Efekti solda veya sağda çalar, vurgularda müziği kısa süre kısar."""
        if not self.hazir or not self.ayarlar["ses"]:
            return
        # Aynı türden seslerin üst üste birikip bozulmasını engelle.
        if ad in ("kupa", "yenilgi", "zafer", "rekor"):
            self.kisma = 3.6
            kanal = pygame.mixer.Channel(3)
            for i in (4, 5, 6, 7, 9, 10):
                pygame.mixer.Channel(i).fadeout(110)
            guc *= 0.85
        elif ad.startswith("maske"):
            self.kisma = 0
            pygame.mixer.Channel(3).fadeout(220)
            kanal = pygame.mixer.Channel(4)
        elif ad == "darbe":
            self.kisma = 0.48
            kanal = pygame.mixer.Channel(5)
        elif ad in ("tas", "kagit", "makas"):
            kanal = pygame.mixer.Channel(6)
        elif ad in ("puan", "karsi", "seri", "esit"):
            kanal = pygame.mixer.Channel(7)
        elif ad in ("odak", "geri", "sec"):
            kanal = pygame.mixer.Channel(8)
        elif ad in ("say0", "say1", "say2"):
            kanal = pygame.mixer.Channel(9)
        elif ad == "savrul":
            kanal = pygame.mixer.Channel(10)
        else:
            kanal = pygame.mixer.find_channel()
        if not kanal:
            return
        # Çalan kanal yeniden başlarken SDL önceki stereo ayarını sıfırlar.
        kanal.stop()
        duzey = guc * self.ayarlar["ses_duzeyi"] * 0.0046
        kanal.set_volume(duzey * min(1, 1 - yon), duzey * min(1, 1 + yon))
        kanal.play(self.efektler[ad])

    def guncelle(self, fark, sahne, kritik):
        """Parçaları başa sarmadan sahneye göre seslerini yumuşakça değiştirir."""
        if not self.hazir:
            return
        self.kisma = max(0, self.kisma - fark)
        katsayi = self.ayarlar["muzik_duzeyi"] / 100
        if not self.ayarlar["muzik"]:
            katsayi = 0
        if sahne in ("mola", "ayar"):
            katsayi *= 0.48
        if self.kisma:
            katsayi *= 0.36
        hedefler = [0.52, 0.40 if sahne == "mac" else 0, 0.27 if kritik else 0]
        for i, kanal in enumerate(self.kanallar):
            hedef = hedefler[i] * katsayi
            hiz = 12 if hedef < self.seviyeler[i] else 2.4
            self.seviyeler[i] += (hedef - self.seviyeler[i]) * min(1, fark * hiz)
            kanal.set_volume(self.seviyeler[i])

    def efektleri_sustur(self):
        """Ayar değiştiğinde başlamış efektleri de kapatır."""
        if self.hazir:
            for i in range(3, 24):
                pygame.mixer.Channel(i).stop()
