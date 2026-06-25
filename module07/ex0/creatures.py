import typing
from abc import ABC, abstractmethod

class Creature(ABC):
    def __init__(self) -> None:
        self.type: str = 'no'

    @abstractmethod
    def attack(self) -> None:
        pass

    def describe(self) -> None:
        print(f"{self.__class__.__name__} is a {self.type} type Creature")


class Flameling(Creature):
    def __init__(self) -> None:
        self.type: str = 'Fire'

    def attack(self) -> None:
        print(f"{self.__class__.__name__} uses Ember!")


class Pyrodon(Creature):
    def __init__(self) -> None:
        self.type: str = 'Fire/Flying'

    def attack(self) -> None:
        print(f"{self.__class__.__name__} uses Flamethrower!")


class Aquabub(Creature):
    def __init__(self) -> None:
        self.type: str = 'Water'

    def attack(self) -> None:
        print(f"{self.__class__.__name__} uses Water Gun!")


class Torragon(Creature):
    def __init__(self) -> None:
        self.type: str = 'Water'

    def attack(self) -> None:
        print(f"{self.__class__.__name__} uses Hydro Pump!")


