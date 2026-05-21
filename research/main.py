from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass
class ResearchConfig:
    market: str = "undecided"
    strategy: str = "etf_rotation"
    start_date: date = date(2024, 1, 1)
    end_date: date = date(2025, 12, 31)


def main() -> None:
    config = ResearchConfig()
    print("research bootstrap")
    print(f"market={config.market}")
    print(f"strategy={config.strategy}")
    print(f"window={config.start_date} -> {config.end_date}")


if __name__ == "__main__":
    main()
