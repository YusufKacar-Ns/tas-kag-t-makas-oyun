"""Kalıcı profil ve maç ödülleri. Yalnızca standart Python kullanır."""

import json
from pathlib import Path

from kurallar import RAKIPLER

KAYIT = Path(__file__).resolve().with_name("kayit.json")
UNVANLAR = ("Çırak", "Gezgin", "Muhafız", "Düellocu", "Kılıç Ustası", "Gölge", "Efsane")
ESIKLER = (0, 100, 250, 500, 850, 1300, 2000)
BASARIMLAR = (
    ("İlk kıvılcım", "Bir düello kazan.", "kivilcim"),
    ("Üç mühür", "Bir maçta üç tur üst üste kazan.", "alev"),
    ("Kusursuz", "En az üç puanla, puan vermeden kazan.", "kalkan"),
    ("Son nefes", "0–2 geriden gelip düelloyu kazan.", "ay"),
    ("Gün batımı", "Günhan’ı yen.", "gunes"),
    ("Tutulma", "Dört maskenin kupasını kazan.", "kupa"),
    ("Şimşek", "Yıldırım’da beş puana ulaş.", "simsek"),
    ("Fırtına", "Yıldırım’da on puana ulaş.", "ruzgar"),
)
VARSAYILAN = {
    "mac": 0,
    "galibiyet": 0,
    "kupa": 0,
    "xp": 0,
    "asama": 0,
    "rekor": 0,
    "kosu": 0,
    "seri": 0,
    "basarim": [],
    "yenilen": [0, 0, 0, 0],
    "muzik": True,
    "ses": True,
    "muzik_duzeyi": 60,
    "ses_duzeyi": 80,
    "hareket": True,
    "sarsinti": True,
    "tam": False,
    "hizli": False,
    "hedef": 3,
    "iz": 0,
}


def yeni_profil():
    """Her oyuncu için birbirinden bağımsız listeler üretir."""
    return {ad: deger.copy() if isinstance(deger, list) else deger for ad, deger in VARSAYILAN.items()}


def kayit_oku(yol=KAYIT):
    """Eski sürümleri tamamlar ve geçersiz alanları tek tek onarır."""
    veri = yeni_profil()
    try:
        eski = json.loads(yol.read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError):
        return veri
    if not isinstance(eski, dict):
        return veri
    sinirlar = {"muzik_duzeyi": 100, "ses_duzeyi": 100, "asama": 3, "iz": 2}
    for ad, varsayilan in veri.items():
        deger = eski.get(ad)
        if type(deger) is not type(varsayilan):
            continue
        if type(deger) is int and not 0 <= deger <= sinirlar.get(ad, 999999999):
            continue
        if ad == "hedef" and deger not in (1, 3, 5):
            continue
        if ad == "basarim":
            deger = sorted({i for i in deger if type(i) is int and 0 <= i < len(BASARIMLAR)})
        if ad == "yenilen" and (
            len(deger) != 4 or not all(type(i) is int and 0 <= i < 1000000000 for i in deger)
        ):
            continue
        veri[ad] = deger
    veri["galibiyet"] = min(veri["mac"], veri["galibiyet"])
    if veri["iz"] > iz_siniri(veri):
        veri["iz"] = 0
    return veri


def kaydet(veri, yol=KAYIT):
    """Yeni kayıt tamamlanınca eskiyle değiştirir, yazamazsa oyunu kesmez."""
    gecici = yol.with_suffix(".tmp")
    try:
        gecici.write_text(json.dumps(veri, indent=2, ensure_ascii=False), encoding="utf-8")
        gecici.replace(yol)
        return True
    except OSError:
        return False


def rutbe(xp):
    """Ulaşılan en yüksek deneyim eşiğinin sırasını verir."""
    return max(i for i, esik in enumerate(ESIKLER) if xp >= esik)


def iz_siniri(veri):
    """Açılan başarım sayısına göre kaç yeni ışık renginin seçilebildiğini verir."""
    return min(2, len(veri["basarim"]) // 2)


def geri_dondu(mac):
    """Oyuncu ilk sayısını almadan rakip iki puana ulaşmış mı diye bakar."""
    puanlar = [sonuc for _, _, sonuc in mac.turlar if sonuc]
    return puanlar[:2] == [-1, -1]


def odullendir(veri, mac, turnuva=False):
    """Biten maçın ödüllerini bir defa işler ve özet için değişimleri döndürür."""
    if not mac.bitti() or hasattr(mac, "odul"):
        return None
    puan = mac.oyuncu_puani
    zafer = not mac.yildirim and puan == mac.hedef
    sira = RAKIPLER.index(mac.rakip)
    kupa = zafer and turnuva and sira == len(RAKIPLER) - 1
    rekor = mac.yildirim and puan > veri["rekor"]
    if mac.yildirim:
        veri["kosu"] += 1
        veri["rekor"] = max(veri["rekor"], puan)
    else:
        veri["mac"] += 1
        if zafer:
            veri["galibiyet"] += 1
            veri["yenilen"][sira] += 1
            if turnuva:
                veri["asama"] = 0 if kupa else sira + 1
                veri["kupa"] += int(kupa)
    veri["seri"] = max(mac.en_iyi_seri, veri["seri"])
    kosullar = (
        zafer,
        mac.en_iyi_seri >= 3,
        zafer and puan >= 3 and not mac.rakip_puani,
        zafer and geri_dondu(mac),
        zafer and sira == 3,
        kupa,
        mac.yildirim and puan >= 5,
        mac.yildirim and puan >= 10,
    )
    yeni = [i for i, saglandi in enumerate(kosullar) if saglandi and i not in veri["basarim"]]
    onceki = veri["xp"]
    eski_iz = iz_siniri(veri)
    veri["basarim"].extend(yeni)
    veri["xp"] += 5 + puan * 6 + 15 * zafer + 60 * kupa + 20 * len(yeni)
    mac.odul = {
        "kupa": kupa,
        "zafer": zafer,
        "rekor": rekor,
        "yeni": yeni,
        "onceki": onceki,
        "iz": eski_iz < iz_siniri(veri),
    }
    return mac.odul
