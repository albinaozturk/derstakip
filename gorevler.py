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


def ozet_goster(gorevler: List[Gorev]) -> str:
    toplam = len(gorevler)
    biten = sum(1 for g in gorevler if g.tamamlandi)
    return f"Toplam gorev: {toplam} | Tamamlanan: {biten}"
