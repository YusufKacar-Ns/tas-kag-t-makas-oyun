"""Girdi, zaman, sahne geçişleri ve ana oyun döngüsü."""

import pygame

from cizim import ALTIN, BOYUT, tip
from ekranlar import ciz
from ilerleme import iz_siniri, kaydet, kayit_oku, odullendir
from kurallar import CAN, HAMLELER, RAKIPLER, Mac, tur_sonucu
from sahne import SAYIM, VURUS, on_yukle
from ses import Sesler
from simgeler import simge


class Oyun:
    """Görünen sayfayı ve maçın hangi anında olunduğunu saklar."""

    def __init__(self):
        """Kayıtlı ayarları uygular ve ana menüyü açar."""
        self.kayit = kayit_oku()
        self.sesler = Sesler(self.kayit)
        self.calisiyor = True
        self.zaman = self.sure = 0
        self.bakis = [0, 0]
        self.hedef_bakis = [0, 0]
        self.mac = None
        self.mod = "hizli"
        self.evre = "sec"
        self.tuslar = []
        self.koseler = []
        self.eski = self.donuk = None
        self.bildirim = ""
        self.bildirim_sure = 0
        self.ilk_sonuc = False
        self.ayar_donus = "ana"
        self.gec("ana", "hizli")

    def gec(self, sayfa, odak):
        """Yeni ekranla birlikte odak, zaman ve tıklanabilir bölgeleri yeniler."""
        self.degisti = True
        self.sayfa = sayfa
        self.sayfa_sure = 0
        self.odak = odak
        self.uzerinde = None
        self.tuslar.clear()
        self.koseler.clear()

    def bildir(self, metin):
        """Kısa mesajı üstte iki saniye gösterir."""
        self.bildirim = metin
        self.bildirim_sure = 2

    def sakla(self):
        """Yazma hatasında oyuncuyu uyarır."""
        if not kaydet(self.kayit):
            self.bildir("Kayıt yazılamadı. İlerleme bu oturumda geçerli.")

    def mac_baslat(self, sira):
        """Seçilen mod, hedef ve maskeye göre yeni bir karşılaşma kurar."""
        self.sira = sira
        hedef = self.kayit["hedef"] if self.mod == "hizli" else 3
        self.mac = Mac(RAKIPLER[sira], hedef, self.mod == "yildirim")
        self.evre = "sec"
        self.sure = 0
        self.son_uyari = 3
        self.sesler.cal("maske" + str(sira))
        self.gec("mac", "0")

    def kritik(self):
        """Son can veya maç puanında gerilim katmanını açar."""
        if self.sayfa != "mac" or self.mac.bitti():
            return False
        if self.mac.yildirim:
            return self.mac.rakip_puani == CAN - 1
        return max(self.mac.oyuncu_puani, self.mac.rakip_puani) == self.mac.hedef - 1

    def mola(self):
        """Hamle seçimi de dahil maçı olduğu yerde durdurur."""
        if self.mac.bitti():
            self.turu_gec()
            return
        self.onceki_odak = self.odak
        self.sesler.cal("mola")
        self.gec("mola", "devam")

    def geri(self):
        """Geçerli sayfanın bir üst ekranına döner."""
        if self.sayfa == "mac":
            self.mola()
            return
        self.sesler.cal("geri")
        if self.sayfa == "incele":
            self.ilk_sonuc = False
            self.gec("sonuc", "incele")
        elif self.sayfa == "ana":
            self.gec("cikis", "vazgec")
        elif self.sayfa == "mola":
            self.gec("mac", self.onceki_odak)
        elif self.sayfa == "ayar":
            self.gec(self.ayar_donus, "ayar")
        else:
            odak = {
                "hizli": "hizli",
                "yol": "turnuva",
                "firtina": "yildirim",
                "profil": "profil",
                "sonuc": self.mod,
            }
            self.gec("ana", odak.get(self.sayfa, "hizli"))

    def ayarla(self, kod, adim=1, dongu=False):
        """Seçili ayarı değiştirir ve kalıcı kayda yazar."""
        veri = self.kayit
        if kod in ("ses_duzeyi", "muzik_duzeyi"):
            deger = veri[kod]
            veri[kod] = min(100, max(0, deger + 10 * adim))
            if deger == 100 and dongu:
                veri[kod] = 0
            veri[kod.split("_")[0]] = veri[kod] > 0
        elif kod == "hedef":
            hedefler = (1, 3, 5)
            veri[kod] = hedefler[(hedefler.index(veri[kod]) + adim) % 3]
        elif kod == "iz":
            sinir = iz_siniri(veri)
            if not sinir:
                self.bildir("İkinci başarımda yeni bir ışık rengi açılır.")
            veri[kod] = (veri[kod] + adim) % (sinir + 1)
        else:
            veri[kod] = not veri[kod]
            if kod in ("ses", "muzik") and veri[kod] and not veri[kod + "_duzeyi"]:
                veri[kod + "_duzeyi"] = 60
        if not veri["ses"]:
            self.sesler.efektleri_sustur()
        self.sesler.cal("odak")
        self.sakla()

    def sec(self, kod):
        """Klavye ve fareyle verilen ortak komutları çalıştırır."""
        if kod == "geri":
            self.geri()
            return
        if self.sayfa == "ayar":
            self.ayarla(kod, dongu=True)
            return
        self.sesler.cal("sec")
        if kod == "ana" or kod == "vazgec":
            self.gec("ana", self.mod if kod == "ana" else "hizli")
        elif kod == "cik":
            self.calisiyor = False
        elif kod == "incele":
            self.inceleme = len(self.mac.turlar) - 1
            self.gec("incele", "onceki")
        elif kod in ("onceki", "sonra"):
            self.incele(1 if kod == "sonra" else -1)
        elif kod == "ayar":
            self.ayar_donus = self.sayfa
            self.gec("ayar", "muzik_duzeyi")
        elif kod == "profil":
            self.gec("profil", "ana")
        elif kod == "kural":
            self.ornek = 0
            self.ders_sonucu = None
            self.gec("kural", "0")
        elif kod in ("hizli", "turnuva", "yildirim"):
            self.mod = kod
            if kod == "hizli":
                self.gec("hizli", "0")
            elif kod == "turnuva":
                self.gec("yol", "basla")
            else:
                self.gec("firtina", "basla")
        elif kod == "basla":
            self.mac_baslat(self.kayit["asama"] if self.mod == "turnuva" else 0)
        elif kod == "tekrar":
            self.mac_baslat(0 if self.mac.yildirim else self.sira)
        elif kod == "devam":
            self.gec("mac", self.onceki_odak)
        elif self.sayfa == "hizli":
            self.mac_baslat(int(kod))
        elif self.sayfa == "kural":
            self.odak = kod
            self.ders_sonucu = tur_sonucu(HAMLELER[int(kod)], HAMLELER[self.ornek])
            if self.ders_sonucu == 1:
                self.ornek = (self.ornek + 1) % 3
            self.sesler.cal("puan" if self.ders_sonucu == 1 else "esit")
        elif self.sayfa == "mac" and self.evre == "sec":
            self.odak = kod
            self.hamle = HAMLELER[int(kod)]
            self.sesler.cal("say0")
            self.evre = "say"
            self.sure = 0
            self.tuslar.clear()

    def incele(self, adim):
        """Son maçın kayıtlı kararları arasında yeni hamle üretmeden gezer."""
        self.inceleme = (self.inceleme + adim) % len(self.mac.turlar)

    def ac(self, zaman_asimi=False):
        """İki hamleyi aynı anda açıklar ve son puanda ilerlemeyi kaydeder."""
        if zaman_asimi:
            sonuc = self.mac.sure_doldu()
        else:
            sonuc = self.mac.oyna(self.hamle)
        self.evre = "ac"
        self.sure = 0
        if zaman_asimi:
            self.sesler.cal("mola")
        else:
            self.sesler.cal("darbe", -0.17 * sonuc, 0.8)
            oyuncu, rakip, _ = self.mac.turlar[-1]
            kazanan = oyuncu if sonuc == 1 else rakip
            ad = ("tas", "kagit", "makas")[HAMLELER.index(kazanan)]
            self.sesler.cal(ad, 0.38 * sonuc, 0.79)
        if self.mac.bitti():
            odullendir(self.kayit, self.mac, self.mod == "turnuva")
            self.sakla()

    def turu_gec(self):
        """Yeni tura başlar veya maç sonunun müziğini seçer."""
        if self.mac.bitti():
            odul = self.mac.odul
            self.sonraki = "tekrar"
            self.ilk_sonuc = True
            if self.mod == "turnuva" and odul["zafer"]:
                self.sonraki = "turnuva"
            ses = "zafer" if odul["zafer"] else "yenilgi"
            if odul["kupa"]:
                ses = "kupa"
            if odul["rekor"]:
                ses = "rekor"
            self.sesler.cal(ses)
            self.gec("sonuc", self.sonraki)
        else:
            self.evre = "sec"
            self.sure = 0
            self.son_uyari = 3
            sira = RAKIPLER.index(self.mac.rakip)
            if sira != self.sira:
                self.sesler.cal("maske" + str(sira))
                self.sira = sira
                self.degisti = True
                self.sayfa_sure = 0

    def guncelle(self, fark):
        """Animasyonları geçen saniyeyle ilerletir, bekleme komutu kullanmaz."""
        once = self.sayfa_sure
        self.sayfa_sure += fark
        self.bildirim_sure -= fark
        self.sesler.guncelle(fark, self.sayfa, self.kritik())
        if (
            self.sayfa == "sonuc"
            and once < 0.95 <= self.sayfa_sure
            and self.ilk_sonuc
            and self.mac.odul["yeni"]
        ):
            self.sesler.cal("acildi", guc=0.65)
        if self.sayfa in ("mola", "ayar"):
            return
        self.zaman += fark
        for i in (0, 1):
            self.bakis[i] += (self.hedef_bakis[i] - self.bakis[i]) * min(1, fark * 5)
        if self.sayfa != "mac":
            return
        once = self.sure
        if self.evre != "sec" and self.kayit["hizli"]:
            fark *= 1.36
        self.sure += fark
        if self.evre == "say":
            for i in (1, 2):
                if once < VURUS * i <= self.sure:
                    self.sesler.cal("say" + str(i))
            if once < VURUS * 3 <= self.sure:
                self.sesler.cal("savrul")
            if self.sure >= SAYIM:
                self.ac()
        elif self.evre == "ac":
            if once < 0.19 <= self.sure:
                sonuc = self.mac.turlar[-1][2]
                ad = {1: "puan", 0: "esit", -1: "karsi"}[sonuc]
                self.sesler.cal("seri" if self.mac.seri >= 2 else ad, -0.35 * sonuc)
            if self.sure >= (1.22 if self.mac.yildirim else 1.76):
                self.turu_gec()
        elif self.mac.yildirim:
            kalan = self.mac.sure_siniri() - self.sure
            if kalan <= 0:
                self.ac(True)
            elif kalan < self.son_uyari - 1:
                self.son_uyari -= 1
                self.sesler.cal("uyari")

    def odakla(self, kod):
        """Düğme değişimini yalnızca bir defa seslendirir."""
        if kod != self.odak:
            self.odak = kod
            self.sesler.cal("odak")

    def tus_basildi(self, tus, ters=False):
        """Kısayolları, sıra ile gezinmeyi ve hamleleri yönetir."""
        sayilar = (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4)
        onay = (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER)
        kisayol = {pygame.K_m: "muzik", pygame.K_s: "ses", pygame.K_F11: "tam"}
        if tus in kisayol:
            kod = kisayol[tus]
            self.ayarla(kod)
            if kod != "tam":
                ad = {"ses": "Efektler", "muzik": "Müzik"}[kod]
                self.bildir(ad + (" açıldı" if self.kayit[kod] else " kapatıldı"))
        elif tus == pygame.K_ESCAPE:
            self.geri()
        elif tus == pygame.K_F1 and self.sayfa == "ana":
            self.sec("kural")
        elif self.sayfa == "mac" and self.evre != "sec":
            if self.evre == "ac" and self.sure > 0.32 and tus in onay:
                self.turu_gec()
        elif tus in sayilar and self.sayfa in ("mac", "hizli", "kural"):
            sira = sayilar.index(tus)
            if sira < 3 or self.sayfa == "hizli":
                self.sec(str(sira))
        elif self.sayfa == "incele" and tus in (pygame.K_LEFT, pygame.K_RIGHT):
            self.odakla("onceki" if tus == pygame.K_LEFT else "sonra")
            self.incele(1 if tus == pygame.K_RIGHT else -1)
        elif self.sayfa == "ayar" and tus in (pygame.K_LEFT, pygame.K_RIGHT):
            self.ayarla(self.odak, 1 if tus == pygame.K_RIGHT else -1)
        elif self.tuslar:
            kodlar = [kod for kod, _ in self.tuslar]
            if tus in onay:
                self.sec(self.odak)
            elif tus in (pygame.K_TAB, pygame.K_LEFT, pygame.K_UP, pygame.K_RIGHT, pygame.K_DOWN):
                geri = tus in (pygame.K_UP, pygame.K_LEFT) or (tus == pygame.K_TAB and ters)
                i = kodlar.index(self.odak) if self.odak in kodlar else 0
                self.odakla(kodlar[(i + (-1 if geri else 1)) % len(kodlar)])

    def fare(self, konum, tiklandi):
        """Fare koordinatından etkin komutu bulur ve paralaks hedefini ayarlar."""
        self.hedef_bakis = [(640 - konum[0]) / 90, (360 - konum[1]) / 88]
        self.uzerinde = None
        for kod, alan in self.koseler:
            if alan.collidepoint(konum):
                self.uzerinde = kod
                if tiklandi:
                    self.sec(kod)
                return
        if self.sayfa == "mac" and self.evre == "ac" and self.sure > 0.32 and tiklandi:
            self.turu_gec()
            return
        for kod, alan in self.tuslar:
            if alan.collidepoint(konum):
                self.odakla(kod)
                if tiklandi:
                    if self.sayfa == "ayar":
                        self.ayarla(kod, -1 if konum[0] < 862 else 1)
                    else:
                        self.sec(kod)
                return


def pencere_ac(tam):
    """Masaüstüne sığan veya tam ekran bir pencere oluşturur."""
    en, boy = pygame.display.get_desktop_sizes()[0]
    if tam:
        return pygame.display.set_mode((en, boy), pygame.FULLSCREEN)
    oran = max(0.3, min(1, (en - 50) / 1280, (boy - 94) / 720))
    return pygame.display.set_mode((int(1280 * oran), int(720 * oran)), pygame.RESIZABLE)


def baslat():
    """Kullanıcı girdisi, oyun güncellemesi ve görüntüyü 60 kare hedefiyle yineler."""
    pygame.display.init()
    pygame.font.init()
    tip.cache_clear()  # Aynı Python oturumunda yeniden açılışta eski fontları bırak.
    pygame.display.set_caption("Tutulma  •  Taş Kâğıt Makas")
    pygame.display.set_icon(simge("gunes", 64, ALTIN))
    oyun = Oyun()
    tam = oyun.kayit["tam"]
    pencere = pencere_ac(tam)
    ekran = pygame.Surface(BOYUT).convert()
    ciz(ekran, oyun)
    alan = ekran.get_rect().fit(pencere.get_rect())
    pencere.blit(pygame.transform.smoothscale(ekran, alan.size), alan)
    pygame.display.flip()
    on_yukle()
    saat = pygame.time.Clock()
    while oyun.calisiyor:
        fark = min(saat.tick(60) / 1000, 0.1)
        alan = ekran.get_rect().fit(pencere.get_rect())
        for olay in pygame.event.get():
            if olay.type == pygame.QUIT:
                oyun.calisiyor = False
            elif olay.type == pygame.WINDOWFOCUSLOST and oyun.sayfa == "mac":
                oyun.mola()
            elif olay.type == pygame.KEYDOWN:
                oyun.tus_basildi(olay.key, getattr(olay, "mod", 0) & pygame.KMOD_SHIFT)
            elif olay.type == pygame.MOUSEMOTION or (
                olay.type == pygame.MOUSEBUTTONDOWN and olay.button == 1
            ):
                x = (olay.pos[0] - alan.x) * 1280 / max(1, alan.width)
                y = (olay.pos[1] - alan.y) * 720 / max(1, alan.height)
                if 0 <= x < 1280 and 0 <= y < 720:
                    oyun.fare((x, y), olay.type == pygame.MOUSEBUTTONDOWN)
        if tam != oyun.kayit["tam"]:
            tam = oyun.kayit["tam"]
            pencere = pencere_ac(tam)
            alan = ekran.get_rect().fit(pencere.get_rect())
        oyun.guncelle(fark)
        ciz(ekran, oyun)
        pencere.fill((0, 0, 0))
        if alan.size == BOYUT:
            pencere.blit(ekran, alan)
        elif alan.width and alan.height:
            pencere.blit(pygame.transform.smoothscale(ekran, alan.size), alan)
        pygame.display.flip()
    pygame.quit()
