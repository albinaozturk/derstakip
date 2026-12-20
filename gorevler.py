"""DersTakip gorev yonetimi modulu."""

from dataclasses import dataclass
from typing import List


@dataclass
class Gorev:
    ders: str
    baslik: str
    teslim_tarihi: str
    oncelik: int = 2
    tamamlandi: bool = False


def oncelige_gore_sirala(gorevler: List[Gorev]) -> List[Gorev]:
    return sorted(gorevler, key=lambda g: (g.tamamlandi, g.oncelik, g.teslim_tarihi))


def ozet_goster(gorevler: List[Gorev]) -> str:
    toplam = len(gorevler)
    biten = sum(1 for g in gorevler if g.tamamlandi)
    acil = sum(1 for g in gorevler if not g.tamamlandi and g.oncelik == 1)
    oran = (biten / toplam * 100) if toplam else 0.0
    return f"Toplam: {toplam} | Biten: {biten} (%{oran:.1f}) | Acil: {acil}"
