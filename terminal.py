import random

hp = {
    "player":50,
    "enemy":50
}

print(f"You are in a massive battle with swords and magic, You must choose wether to use sword, heal or magic with 1)Swords 2)heal 3)magic \n You start with {hp['player']} and you opponent {hp['enemy']}")

turn = 0 
while hp['enemy'] > 0 and hp['player'] > 0:
    sword = random.randint(1, 10)
    heal = random.randint(1, 10)
    magic = random.randint(5, 10)
    chance = random.randint(1,10)

    if turn % 2 == 0:
        print("players turn")
        chance = random.randint(1,10)
        if chance > 2:
           choice = int(input("1) Sword 2) Heal 3) Magic: "))
           if choice == 1:
                chance = random.randint(1,10)
                if chance > 3:
                    hp['enemy'] = max(0, hp['enemy'] - sword)
                    print(f'You hit for {sword}. Enemy is at {hp["enemy"]} HP')
                else:
                   print("You missed a swing")
           elif choice == 2:
                chance = random.randint(1,10)
                if chance > 5:
                   hp['player'] = min(50, hp['player'] + heal)
                   print(f'You healed {heal}. You are at {hp["player"]} HP')
                else:
                    print("You weren't able to cast heal")
           elif choice == 3:
                chance = random.randint(1,10)
                if chance > 6:
                  hp['enemy'] = max(0, hp['enemy'] - magic)
                  print(f'Your magic hits for {magic}. Enemy is at {hp["enemy"]} HP')
                else:
                   print('You missed')    
           else:
               print("Wrong input")
        else:
         turn += 1
    else:
        print("Enemy's turn")
        action = random.choice(["sword", "heal", "magic"])

        if action == "sword":
            chance = random.randint(1, 10)
            if chance <= 3:
                dmg = random.randint(1, 10)
                hp['player'] = max(0, hp['player'] - dmg)
                print(f"Enemy slashes you for {dmg}. You now {hp['player']} HP.")
            else:
                print("Enemy missed!")

        elif action == "heal":
            chance = random.randint(1, 10) 
            if chance <= 5:
                heal = random.randint(1, 10)
                hp['enemy'] = min(50, hp['enemy'] + heal)
                print(f"Enemy heals {heal}. Enemy now {hp['enemy']} HP.")
            else:
                print("Enemy heal failed.")
        else:  
            chance = random.randint(1, 10)  
            if chance <= 6:
                dmg = random.randint(1, 10)
                hp['player'] = max(0, hp['player'] - dmg)
                print(f"Enemy casts for {dmg}. You now {hp['player']} HP.")
            else:
                print("Enemy missed.")


    turn = 1 - turn

    