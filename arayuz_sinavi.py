"""İsteğe bağlı ekran ve ses sınaması. Oyuncunun kaydına dokunmaz."""

import os
import tempfile
from pathlib import Path
from unittest.mock import patch

from ilerleme import kaydet, kayit_oku, yeni_profil
from kurallar import HAMLELER, YENER, cevap_bul
from oyun import pygame_hazirla

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
pygame_hazirla()

import pygame

from arena import Oyun, baslat
from cizim import BOYUT, VERI
from ekranlar import ciz
from sahne import on_yukle


def ekranlari_sina(yol):
    """Sanal ekran üzerinde fare ve tuşlarla üç modu baştan sona oynar."""
    pygame.display.init()
    pygame.font.init()
    ekran = pygame.display.set_mode(BOYUT)
    on_yukle()
    oyun = Oyun()
    assert oyun.sesler.hazir
    sureler = [parca.get_length() for parca in oyun.sesler.parcalar]
    assert len(set(sureler)) == 1 and min(sureler) > 60
    assert len(oyun.sesler.efektler) == 26
    assert len(list((VERI / "el").glob("*.png"))) == 26

    def ilerlet(sn=0.02):
        """Gerçek zaman beklemeden zamanı ve ekranı ilerletir."""
        while sn > 0.0001:
            adim = min(sn, 0.04)
            oyun.guncelle(adim)
            sn -= adim
        ciz(ekran, oyun)
        pygame.display.flip()
        kodlar = [kod for kod, _ in oyun.tuslar]
        assert not kodlar or oyun.odak in kodlar, (oyun.sayfa, oyun.odak)

    def bas(tus):
        """Tek klavye olayı gönderir."""
        oyun.tus_basildi(tus)
        ilerlet()

    def tikla(kod):
        """Gerçekte çizilen düğmenin ortasına tıklar."""
        alan = dict(oyun.tuslar + oyun.koseler)[kod]
        oyun.fare(alan.center, True)
        ilerlet()

    def oyna(kazan=True):
        """Test için saklanan rakip hamlesini okuyup sonucu belirler."""
        hazir = oyun.mac.bilgisayar
        hamle = cevap_bul(hazir) if kazan else YENER[hazir]
        bas(pygame.K_1 + HAMLELER.index(hamle))
        assert oyun.evre == "say"
        ilerlet(0.84)
        ilerlet(0.15)
        assert oyun.evre == "ac"
        assert oyun.mac.turlar[-1][:2] == (hamle, hazir)
        ilerlet(0.18)
        ilerlet(0.22)
        bas(pygame.K_SPACE)

    ilerlet()
    bas(pygame.K_F1)
    for i in (2, 3, 1):
        tikla(str(i - 1))
        assert oyun.ders_sonucu == 1
    tikla("geri")
    tikla("ayar")
    oyun.fare((735, 203), True)
    assert oyun.kayit["muzik_duzeyi"] == 50
    oyun.fare((989, 203), True)
    assert oyun.kayit["muzik_duzeyi"] == 60
    for tus in (pygame.K_m, pygame.K_s, pygame.K_s, pygame.K_m):
        bas(tus)
    for kod in ("sarsinti", "hareket", "iz", "tam", "tam"):
        tikla(kod)
    bas(pygame.K_ESCAPE)
    tikla("hizli")
    bas(pygame.K_4)
    bas(pygame.K_1)
    ilerlet(0.16)
    bas(pygame.K_ESCAPE)
    t = oyun.sure
    tikla("ayar")
    tikla("hareket")
    tikla("sarsinti")
    bas(pygame.K_ESCAPE)
    ilerlet(5)
    assert oyun.sure == t and oyun.sayfa == "mola"
    tikla("ana")
    assert oyun.kayit["mac"] == 0
    tikla("turnuva")
    tikla("basla")
    for _ in range(3):
        oyna(False)
    assert oyun.sayfa == "sonuc" and not oyun.mac.odul["zafer"]
    tikla("tekrar")
    for i in range(4):
        assert oyun.sira == i
        for _ in range(3):
            oyna()
        assert oyun.sayfa == "sonuc"
        ilerlet(1.12)
        tikla("incele")
        bas(pygame.K_RIGHT)
        assert oyun.inceleme == 0
        tikla("onceki")
        assert oyun.inceleme == 2
        bas(pygame.K_ESCAPE)
        if i < 3:
            tikla("turnuva")
            tikla("basla")
    assert kayit_oku(yol)["kupa"] == 1
    tikla("ana")
    tikla("profil")
    tikla("ana")
    tikla("yildirim")
    tikla("basla")
    for _ in range(10):
        oyna()
    for _ in range(3):
        ilerlet(oyun.mac.sure_siniri() + 0.05)
        assert oyun.mac.turlar[-1][0] is None
        ilerlet(1.35)
    assert oyun.sayfa == "sonuc" and oyun.mac.odul["rekor"]
    tikla("incele")
    tikla("geri")
    tikla("ana")
    bas(pygame.K_ESCAPE)
    tikla("cik")
    assert not oyun.calisiyor
    assert kayit_oku(yol)["rekor"] == 10
    pygame.quit()


def donguyu_sina():
    """Tam ekran, odağı kaybetme ve çıkış olaylarını ana döngüye iletir."""
    olay = pygame.event.Event
    kareler = iter(
        [
            [],
            [olay(pygame.KEYDOWN, key=pygame.K_RETURN)],
            [olay(pygame.KEYDOWN, key=pygame.K_1)],
            [olay(pygame.WINDOWFOCUSLOST)],
            [olay(pygame.KEYDOWN, key=pygame.K_F11)],
            [olay(pygame.KEYDOWN, key=pygame.K_F11)],
            [olay(pygame.QUIT)],
        ]
    )
    with patch("pygame.event.get", side_effect=kareler):
        baslat()


def tumunu_sina():
    """Asıl kayıt yerine geçici bir dosya bağlar ve ses yokluğunu da dener."""
    with tempfile.TemporaryDirectory() as dizin:
        yol = Path(dizin) / "deneme.json"

        def gecici_kayit(veri):
            """Yalnızca sınama dizinine yazar."""
            return kaydet(veri, yol)

        with patch("arena.kayit_oku", side_effect=yeni_profil), patch("arena.kaydet", gecici_kayit):
            ekranlari_sina(yol)
            with patch("pygame.mixer.init", side_effect=pygame.error("Deneme")):
                donguyu_sina()
    print("Sanal ekran, ses, sessiz açılış, menüler, üç mod ve kayıt sınamaları geçti.")


if __name__ == "__main__":
    tumunu_sina()
