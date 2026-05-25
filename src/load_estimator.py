from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path

import yaml


class LoadStatus(str, Enum):
    EMPTY = "empty"
    HALF = "half"
    FULL = "full"


@dataclass(frozen=True)
class Thresholds:
    loadhalf: float
    loadfull: float

    @classmethod
    def from_yaml(cls, path: Path) -> Thresholds:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        return cls(loadhalf=float(data["loadhalf"]), loadfull=float(data["loadfull"]))


@dataclass(frozen=True)
class BBox:
    x: float
    y: float
    w: float
    h: float

    @property
    def coef_load(self) -> float:
        if self.h <= 0:
            return 0.0
        return self.w / self.h

    @property
    def cx(self) -> float:
        return self.x + self.w / 2

    @property
    def cy(self) -> float:
        return self.y + self.h / 2


@dataclass(frozen=True)
class LoadResult:
    ship: BBox
    cabin: BBox
    coef_load: float
    status: LoadStatus


def classify_load(coef: float, thresholds: Thresholds) -> LoadStatus:
    if coef > thresholds.loadhalf:
        return LoadStatus.EMPTY
    if coef < thresholds.loadfull:
        return LoadStatus.FULL
    return LoadStatus.HALF


def estimate_load(ship: BBox, cabin: BBox, thresholds: Thresholds) -> LoadResult:
    coef = cabin.coef_load
    return LoadResult(
        ship=ship,
        cabin=cabin,
        coef_load=coef,
        status=classify_load(coef, thresholds),
    )
