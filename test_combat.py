from unittest.mock import patch
import combat
import pytest

def test_crit():
    with (patch("combat.random.randint", return_value=5)
          , patch("combat.random.randrange", return_value=7)):
        result = combat.calculate_damage(10, 0, 7, 2)

    assert result == 10 
        #(rolls 5 between 1 and 10(str), then multiplies by 2 for crit)

def test_non_crit():
    with (patch("combat.random.randint", return_value=5)
          , patch("combat.random.randrange", return_value=8)):
        result = combat.calculate_damage(10, 0, 7, 2)

    assert result == 5 
        #(rolls 5 between 1 and 10(str), crit rolls outside of 7, so no crit multiplier)

def test_hurt():
    target = 'Goblin 1'
    encounter = [{'name': 'Goblin 1', 'summon_cost': 2, 'health': 3, 'strength': 1}, 
    {'name': 'Goblin 2 ', 'summon_cost': 2, 'health': 3, 'strength': 1}]
    damage = 2
    damaged_encounter = combat.hurt_enemy(encounter, target, damage)
    assert damaged_encounter == [{'name': 'Goblin 1', 'summon_cost': 2, 'health': 1, 'strength': 1},
                                 {'name': 'Goblin 2 ', 'summon_cost': 2, 'health': 3, 'strength': 1}]


def test_kill():
    target = 'Goblin 1'
    encounter = [{'name': 'Goblin 1', 'summon_cost': 2, 'health': 3, 'strength': 1}, 
    {'name': 'Goblin 2 ', 'summon_cost': 2, 'health': 3, 'strength': 1}]
    damage = 3
    dead_encounter = combat.hurt_enemy(encounter, target, damage)
    assert dead_encounter == [{'name': 'Goblin 2 ', 'summon_cost': 2, 'health': 3, 'strength': 1}]
