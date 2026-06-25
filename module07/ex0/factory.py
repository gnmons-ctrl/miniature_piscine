from typing import Any
from abc import ABC, abstractmethod
from . import creatures as _c

class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> _c.Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> _c.Creature:
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> _c.Creature:
        return _c.Flameling()
    
    def create_evolved(self) -> _c.Creature:
        return _c.Pyrodon()
    
class AquaFactory(CreatureFactory):
    def create_base(self) -> _c.Creature:
        return _c.Aquabub()
    
    def create_evolved(self) -> _c.Creature:
        return _c.Torragon()