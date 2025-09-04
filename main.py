from cls import *



print('Welcome to the Small RPG game')

hero =""


while True:
    wantedHero = input("What hero would you like to play as \n(Assassin, Knight, Titan): ").lower()
    match wantedHero:
        case "assassin":
            hero = Assassin(power=10,hp=5,mana=3)
            break
        case "knight":
            hero = Knight(power=7,hp=10,mana=3)
            break
        case"titan":
            hero = Titan(power=4, hp=15, mana=3)
            break
        case _:
            print("You didn't enter a valid Hero\n---------------------------------\n")

print(hero.power)

