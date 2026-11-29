class Character:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def fight(self, enemy):
        print(self.name, "attacks", enemy.name)
        enemy.health -= self.attack
        print(enemy.name, "has", enemy.health, "HP left.")

    def is_alive(self):
        return self.health > 0


class Hero(Character):
    def __init__(self, name, health, attack):
        super().__init__(name, health, attack)

    def heal(self):
        self.health += 20
        print(self.name, "heals! Health:", self.health)


class Enemy(Character):
    def __init__(self, name, health, attack):
        super().__init__(name, health, attack)

    def special_attack(self, hero):
        print(self.name, "uses a special attack!")
        hero.health -= self.attack * 2
        print(hero.name, "has", hero.health, "HP left.")


hero = Hero("Knight", 100, 25)
enemy = Enemy("Dragon", 100, 15)

while hero.is_alive() and enemy.is_alive():
    hero.fight(enemy)

    if enemy.is_alive():
        enemy.fight(hero)

if hero.is_alive():
    print("Hero wins!")
else:
    print("Enemy wins!")
