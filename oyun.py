"""Tek komutla başlatma. Oyunun asıl akışı arena.py dosyasındadır."""

import importlib
import os
import subprocess
import sys
import sysconfig
from pathlib import Path

DIZIN = Path(__file__).resolve().parent
SISTEM = sysconfig.get_platform().replace("-", "_")
PAKETLER = DIZIN / ".paketler" / SISTEM / sys.implementation.cache_tag


def pygame_hazirla():
    """Pygame yoksa yalnızca oyun klasörüne kurar, sistem kurulumuna dokunmaz."""
    os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
    sys.path.insert(0, str(PAKETLER))
    try:
        importlib.import_module("pygame")
    except ModuleNotFoundError:
        print("İlk açılış için pygame-ce kuruluyor...", flush=True)
        komut = [
            sys.executable,
            "-m",
            "pip",
            "install",
            "--disable-pip-version-check",
            "--only-binary=:all:",
            "--target",
            str(PAKETLER),
            "--upgrade",
            "-r",
            str(DIZIN / "requirements.txt"),
        ]
        # Kullanıcı uyumlu bir yerel paket sağlamışsa pip yalnızca o dizine bakar.
        surum = f"cp{sys.version_info.major}{sys.version_info.minor}"
        kalip = f"pygame_ce-*-{surum}-{surum}-{SISTEM}.whl"
        if sys.implementation.name == "cpython" and any((DIZIN / "kurulum").glob(kalip)):
            komut.extend(["--no-index", "--find-links", str(DIZIN / "kurulum")])
        if subprocess.call(komut) != 0:
            sys.exit(
                "Kurulum tamamlanamadı. İnterneti ve pip kurulumunu kontrol edin. "
                "Ayrıntılar README.md dosyasında."
            )
        importlib.invalidate_caches()


if __name__ == "__main__":
    pygame_hazirla()
    from arena import baslat

    baslat()
