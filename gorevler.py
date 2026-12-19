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
    oran = (biten / toplam * 100) if toplam else 0.0
    return f"Toplam: {toplam} | Biten: {biten} | Tamamlanma: %{oran:.1f}"
