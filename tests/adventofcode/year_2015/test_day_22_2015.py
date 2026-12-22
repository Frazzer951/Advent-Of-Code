import pytest

from adventofcode.year_2015.day_22_2015 import apply_effects, boss_turn, player_turn


@pytest.mark.parametrize(
    ["boss_hp", "spells", "expected"],
    [
        (
            13,
            ["poison", "magic_missle"],
            [(10, 0, 250, 13), (10, 0, 77, 13), (2, 0, 77, 10), (2, 0, 24, 3)],
        ),
        (
            14,
            ["recharge", "shield", "drain", "poison", "magic_missle"],
            [
                (10, 0, 250, 14),
                (10, 0, 21, 14),
                (2, 0, 122, 14),
                (2, 7, 110, 14),
                (1, 7, 211, 14),
                (3, 7, 239, 12),
                (2, 7, 340, 12),
                (2, 7, 167, 12),
                (1, 7, 167, 9),
                (1, 0, 114, 2),
            ],
        ),
    ],
)
def test_part_one(boss_hp, spells, expected):
    game = {
        "player_hp": 10,
        "player_mana": 250,
        "player_armor": 0,
        "boss_hp": boss_hp,
        "boss_dmg": 8,
        "shield_timer": 0,
        "poison_timer": 0,
        "recharge_timer": 0,
    }
    turns = []

    def record_turn():
        turns.append((game["player_hp"], game["player_armor"], game["player_mana"], game["boss_hp"]))

    for spell in spells:
        record_turn()
        apply_effects(game)
        player_turn(game, spell)
        record_turn()
        apply_effects(game)
        if game["boss_hp"] > 0:
            boss_turn(game)

    assert expected == turns
    assert game["boss_hp"] <= 0
    assert game["player_hp"] > 0
