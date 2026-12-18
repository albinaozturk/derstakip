"""DersTakip ana uygulama giris noktasi."""

from gorevler import Gorev, ozet_goster


def main() -> None:
    ornek_gorevler = [
        Gorev("Yazilim Muhendisligi", "Git, GitHub ve SVN Raporu", "2026-12-29", oncelik=1),
        Gorev("Veritabani Yonetim Sistemleri", "ER Diyagrami", "2026-12-26", oncelik=2, tamamlandi=True),
    ]
    print(ozet_goster(ornek_gorevler))


if __name__ == "__main__":
    main()
