import random

# DICTIONARIES

player = {
    'actions': 2,
    'health': 20,
    'strength': 5,
    'weapon strength': 0,
    'crit_chance': 10,
    'crit_multi': 2,
    'defense_per_action': 5
}

generic_enemies = [
    {'name': 'Slime', 'summon_cost': 1, 'health': 2, 'strength': 1},
    {'name': 'Goblin', 'summon_cost': 2, 'health': 3, 'strength': 1},
    {'name': 'Skeleton', 'summon_cost': 3, 'health': 4, 'strength': 2},
    {'name': 'Bandit', 'summon_cost': 4, 'health': 3, 'strength': 3},
    {'name': 'Orc', 'summon_cost': 5, 'health': 5, 'strength': 2},
    {'name': 'Troll', 'summon_cost': 6, 'health': 8, 'strength': 4},
]

# GENERIC ACTIONS

def player_turn():
    total_defense = 0
    print(f"Player turn\nchoose {player['actions']} actions:")
    for i in range(player['actions']):
        action = decide_action()
        if action == 'defend':
            total_defense += player['defense_per_action']
        elif action == 'attack':
            target = choose_target(encounter)
            if target:
                damage = calculate_damage(player['strength'], player['weapon strength'], player['crit_chance'], player['crit_multi'])
                encounter = hurt_enemy(encounter, target, damage)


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

def calculate_damage(strength, item_bonus=0, crit_chance = 10, crit_multi = 2):
    dmg = random.randint(1, strength + item_bonus)
    crit_roll = random.randrange(1, 100)
    if crit_roll <= crit_chance:
        dmg *= crit_multi
    return dmg

#  PLAYER ACTIONS

def decide_action():
     action = input("Attack or defend?")
     while True:
        if action not in ['attack', 'defend']:
            print("Invalid action.")
        else:
            return action

def choose_target(encounter):
    target = input("Which enemy would you like to attack? ")
    for enemy in encounter:
        if target == enemy['name']:
            return target
    print("Invalid target.")
    return None

def hurt_enemy(encounter, target, damage):
    for enemy in encounter:
        if target == enemy['name']:
            enemy['health'] -= damage
            if enemy['health'] <= 0:
                encounter.remove(enemy)
    return encounter

#  ENEMY ACTIONS

def attack_player():
    pass

