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
        generic_enemies.remove(target)

player = {
    'health': 20,
    'strength': 5,
    'item_bonus': 2,
    'crit_chance': 10,
    'crit_multi': 2,
    'defense': 5
}

generic_enemies = [
    {'name': 'Slime', 'summon_cost': 1, 'health': 2, 'strength': 1},
    {'name': 'Goblin', 'summon_cost': 2, 'health': 3, 'strength': 1},
    {'name': 'Skeleton', 'summon_cost': 3, 'health': 4, 'strength': 2},
    {'name': 'Bandit', 'summon_cost': 4, 'health': 3, 'strength': 3},
    {'name': 'Orc', 'summon_cost': 5, 'health': 5, 'strength': 2},
    {'name': 'Troll', 'summon_cost': 6, 'health': 8, 'strength': 4},
]

def generate_encounter(budget):
    encounter = []
    enemy_type_counts = {}

    while budget > 0:
        new_enemy = random.choice(generic_enemies).copy()
        base_name = new_enemy['name']

        if new_enemy['summon_cost'] <= budget:
            enemy_type_counts[base_name] = enemy_type_counts.get(base_name, 0) + 1

            encounter.append(new_enemy)
            budget -= new_enemy['summon_cost']
    return encounter

encounter = generate_encounter(6)
for enemy in encounter:
    print(f"{enemy['name']}")