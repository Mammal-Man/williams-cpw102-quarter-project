import random

def calculate_damage(strength, item_bonus=0, crit_chance = 10, crit_multi = 2):
    dmg = random.randint(1, strength + item_bonus)
    crit_roll = random.randrange(1, 100)
    if crit_roll <= crit_chance:
        dmg *= crit_multi
        print("Critical hit!")
    return dmg

def apply_damage(target, damage):
    target['health'] -= damage
    if target['health'] <= 0:
        enemies.remove(target)

player = {
    'health': 20,
    'strength': 5,
    'item_bonus': 2,
    'crit_chance': 10,
    'crit_multi': 2
}

enemies = [
    {'name': 'Slime', 'summon_cost': 1, 'health': 2, 'strength': 1},
    {'name': 'Goblin', 'summon_cost': 2, 'health': 3, 'strength': 1},
    {'name': 'Skeleton', 'summon_cost': 3, 'health': 4, 'strength': 2},
    {'name': 'Bandit', 'summon_cost': 4, 'health': 3, 'strength': 3},
    {'name': 'Orc', 'summon_cost': 5, 'health': 5, 'strength': 2},
    {'name': 'Troll', 'summon_cost': 6, 'health': 8, 'strength': 4},
    {'name': 'Dragon', 'summon_cost': 7, 'health': 10, 'strength': 3}
]

def generate_encounter(budget):
    encounter = []
    while budget > 0:
        enemy = random.choice(enemies)
        if enemy['summon_cost'] <= budget:
            encounter.append(enemy)
            budget -= enemy['summon_cost']
    return encounter

def start_combat(budget):
    encounter =generate_encounter(budget)
    while encounter != []:
        '''
        player turn
        If player chooses attack
        damage = calculate_damage(player['strength'], player['item_bonus']
        , player['crit_chance'], player['crit_multi'])
        target = input("Choose a target to attack: ")
        apply_damage(target, damage)
        '''
        break