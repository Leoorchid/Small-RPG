from abc import abstractmethod
class HeroClasses:
    def __init__(self,power,hp,mana=3):
        self.power=power
        self.mana=mana
        self.hp=hp

    @abstractmethod
    def passive(self):
        pass

class Assassin(HeroClasses):
    def passive(self):
        pass
#All enemies will take damage

class Knight(HeroClasses):
    def passive(self):
        pass
# All enemies will take damage and you gain prots

class Titan(HeroClasses):
    def passive(self):
        pass
# Gain prots per turn
class Enemies:
    def __init__(self,hp,power):
        self.hp=hp
        self.power=power
    @abstractmethod
    def passive(self):
        pass
class Zombie(Enemies):
    def passive(self):
    #ticking damage each turn after po
        pass

