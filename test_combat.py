from unittest.mock import patch
import combat

def test_crit():
    damage = combat.calculate_damage(10, 0, 7, 2)
    with (patch(combat.random.randint, return_value=5)
          , patch(combat.random.randrange, return_value=7)):
        assert damage == 10 
        #(rolls 5 between 1 and 10(str), then multiplies by 2 for crit)

def test_non_crit():
    damage = combat.calculate_damage(10, 0, 7, 2)
    with (patch(combat.random.randint, return_value=5)
          , patch(combat.random.randrange, return_value=8)):
        assert damage == 5 
        #(rolls 5 between 1 and 10(str), crit rolls outside of 7, so no crit multiplier)
