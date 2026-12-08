from typing import List, Tuple

from ex0 import AquaFactory, FlameFactory
from ex0.factories import CreatureFactory

from ex1 import (
    HealingCreatureFactory,
    TransformCreatureFactory,
)

from ex2 import (
    BattleStrategy,
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
)


def battle(opponents: List[Tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]

            c1 = factory1.create_base()
            c2 = factory2.create_base()

            print()
            print("* Battle *")
            print(c1.describe())
            print("vs.")
            print(c2.describe())
            print("now fight!")

            try:
                strategy1.act(c1)
                strategy2.act(c2)
            except InvalidStrategyError as e:
                print("Battle error, aborting tournament: " f"{e}")
                return


if __name__ == "__main__":
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    battle(
        [
            (FlameFactory(), normal),
            (HealingCreatureFactory(), defensive),
        ]
    )

    print()
    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle(
        [
            (FlameFactory(), aggressive),
            (HealingCreatureFactory(), defensive),
        ]
    )

    print()
    print("[(Aquabub+Normal),""(Healing+Defensive)," "(Transform+Aggressive)]")
    battle(
        [
            (AquaFactory(), normal),
            (HealingCreatureFactory(), defensive),
            (TransformCreatureFactory(), aggressive),
        ]
    )
