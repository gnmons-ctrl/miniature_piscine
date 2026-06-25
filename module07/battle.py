from typing import Protocol
from ex0.factory import FlameFactory, AquaFactory, CreatureFactory

class HaveMethods(Protocol):
    def describe(self) -> None:
        ...
    def attack(self) -> None:
        ...


def create_base_and_evolved_test(factory: CreatureFactory) -> None:
    base: HaveMethods = factory.create_base()
    evolved: HaveMethods = factory.create_evolved()
    base.describe()
    base.attack()
    evolved.describe()
    evolved.attack()

def battle(factory: CreatureFactory, factory2: CreatureFactory) -> None:
    base: HaveMethods = factory.create_base()
    base2: HaveMethods = factory2.create_base()

    base.describe()
    print(' vs.')
    base2.describe()
    print(' fight!')
    base.attack()
    base2.attack()

def main() -> None:
    flame_factory = FlameFactory()
    water_factory = AquaFactory()

    for f in [flame_factory, water_factory]:
        print('Testing factory')
        create_base_and_evolved_test(f)
        print()

    print('Testing battle')
    battle(flame_factory, water_factory)

if __name__ == "__main__":
    main()
