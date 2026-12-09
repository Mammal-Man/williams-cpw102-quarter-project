import random

# DICTIONARIES

base_player = {
    'actions': 1,
    'health': 5,
    'strength': 3,
    'crit_chance': 5,
    'crit_multi': 2,
    'defense_per_action': 2
}

player = base_player.copy()

generic_enemies = [
    {'name': 'Slime', 'summon_cost': 1, 'health': 2, 'strength': 1,'action': ""},
    {'name': 'Goblin', 'summon_cost': 2, 'health': 3, 'strength': 2, 'action': ""},
    {'name': 'Bandit', 'summon_cost': 3, 'health': 3, 'strength': 3, 'action': ""},
    {'name': 'Skeleton', 'summon_cost': 4, 'health': 4, 'strength': 3, 'action': ""},
    {'name': 'Orc', 'summon_cost': 5, 'health': 5, 'strength': 4, 'action': ""},
    {'name': 'Troll', 'summon_cost': 6, 'health': 8, 'strength': 5, 'action': ""},
]

# GENERIC ACTIONS

def generate_encounter(budget):
    encounter = []
    enemy_type_counts = {}

    while budget > 0:
        new_enemy = random.choice(generic_enemies).copy()
        base_name = new_enemy['name']

        if new_enemy['summon_cost'] <= budget:
            enemy_type_counts[base_name] = enemy_type_counts.get(base_name, 0) + 1
            new_enemy['name'] = f"{base_name} {enemy_type_counts[base_name]}"
            encounter.append(new_enemy)
            budget -= new_enemy['summon_cost']
    return encounter

def calculate_damage(strength, crit_chance = 10, crit_multi = 2):
    dmg = random.randint(1, strength)
    crit_roll = random.randrange(1, 100)
    if crit_roll <= crit_chance:
        dmg *= crit_multi
        print("Critical hit!")
    return dmg

#  PLAYER ACTIONS

def player_turn(encounter):
    total_defense = 0
    print(f"Player turn\nchoose {player['actions']} actions:")
    for i in range(player['actions']):
        if len(encounter) == 0:
            break
        action = decide_action()
        if action == 'defend':
            total_defense += player['defense_per_action']
            print(f"Player is defending from {total_defense} damage this turn.")
        elif action == 'attack':
            target = choose_target(encounter, action)
            if target:
                damage = calculate_damage(player['strength'], player['crit_chance'], player['crit_multi'])
                encounter = hurt_enemy(encounter, target, damage)
        elif action == 'inspect':
            target = choose_target(encounter, action)
            if target == 'Player' or target == 'Self':
                print(f"Player has {player['health']} health\ncan do 1-{player['strength']} damage\ncan defend from {player['defense_per_action']} damage per action\n has a {player['crit_chance']}% chance to crit for {player['crit_multi']}x damage.")
            elif target:
                for enemy in encounter:
                    if target == enemy['name']:
                        print(f"{enemy['name']} has {enemy['health']} health and {enemy['strength']} strength.")
    return total_defense

def decide_action():
    action = input("Attack, defend or inspect? ")
    while True:
        if action.strip().lower() not in ['attack', 'defend', 'inspect']:
            print("Invalid action.")
            action = input("Attack, defend or inspect? ")
        else:
            break
    return action

def choose_target(encounter, action):
    target = input(f"Which character would you like to {action}? ")
    target = target.strip().title()
    if (target.strip().lower() == 'player' or target.strip().lower() == 'self') and action == 'inspect':
        return target
    while target not in [enemy['name'] for enemy in encounter]:
        print("Invalid target.")
        target = input(f"Which enemy would you like to {action}? ")
        target = target.strip().title()
    
    if target in [enemy['name'] for enemy in encounter]:
        return target

def hurt_enemy(encounter, target, damage):
    for enemy in encounter:
        if target == enemy['name']:
            enemy['health'] -= damage
            print(f"{enemy['name']} takes {damage} damage.")
            if enemy['health'] <= 0:
                print(f"{enemy['name']} has been defeated!")
                encounter.remove(enemy)
    return encounter

def level_up():
    random_stat = random.choice(['health', 'strength', 'defense_per_action', 'crit_chance', 'crit_multi'])
    player[random_stat] += 1
    print(f"Player has leveled up! {random_stat} has increased by 1.")

#  ENEMY ACTIONS

def choose_enemy_action():
    action = random.choice(['attack', 'idle'])
    return action

def enemy_turn(encounter, player_defense):
    for enemy in encounter:
        if enemy['action'] == 'attack':
            attack_player(enemy, player_defense)
        elif enemy['action'] == 'idle':
            pass

def attack_player(source, player_defense):
    damage = calculate_damage(source['strength'], 5, 2)
    print(f"{source['name']} attacks for {damage} damage!")
    if player_defense > 0:
        damage = source['strength'] - player_defense
        if damage < 0:
            damage = 0
    player['health'] -= damage
    print(f"Player has {player['health']} health remaining.")

def main():
    print(f"Welcome to Command Line RPG!\nThis is an infinite rpg combat simulator.\nYou will be ambushed by enemies and must survive as many encounters as possible.\nYour starting stats are:\n{player['health']} health\n1-{player['strength']} damage\n{player['defense_per_action']} defense\n{player['crit_chance']}% chance to crit for {player['crit_multi']}x damage.")
    budget = 2
    encounters_survived = 0
    while player['health'] > 0:
        encounter = generate_encounter(budget)
        print("You are ambushed by ", end = "")
        enemies_counted = 0
        for enemy in encounter:
            enemies_counted += 1
            if enemies_counted == len(encounter):
                if enemies_counted == 1:
                    print(f"{enemy['name']}.")
                else:
                    print(f"and {enemy['name']}.")
            else:
                print(f"{enemy['name']}", end=", ")
        while len(encounter) > 0 and player['health'] > 0:
            for enemy in encounter:
                action = choose_enemy_action()
                enemy['action'] = action
                print(f"{enemy['name']} plans to {action}")
            player_defense = player_turn(encounter)
            enemy_turn(encounter, player_defense)
        if player['health'] > 0:
            print("You have survived the ambush!")
            encounters_survived += 1
            continue_game = input("Would you like to continue? (y/n) ")
            if continue_game.lower() == 'n':
                player['health'] = 0
            elif continue_game.lower() == 'y':
                budget += 1
                level_up()
    print (f"Game Over: You survived {encounters_survived} encounters!")

if __name__ == "__main__":
    main()