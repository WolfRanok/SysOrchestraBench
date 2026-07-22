"""Elo / Bradley–Terry 占位：成对胜负 → 简易 Elo 更新。"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class EloTable:
    """极简 Elo；正式评测可换成 BT / TrueSkill。"""

    k: float = 24.0
    ratings: dict[str, float] = field(default_factory=dict)
    default: float = 1000.0

    def get(self, name: str) -> float:
        return self.ratings.setdefault(name, self.default)

    def update(self, winner: str, loser: str, tie: bool = False) -> None:
        ra, rb = self.get(winner), self.get(loser)
        ea = 1.0 / (1.0 + 10 ** ((rb - ra) / 400.0))
        eb = 1.0 - ea
        if tie:
            sa, sb = 0.5, 0.5
        else:
            sa, sb = 1.0, 0.0
        self.ratings[winner] = ra + self.k * (sa - ea)
        self.ratings[loser] = rb + self.k * (sb - eb)
