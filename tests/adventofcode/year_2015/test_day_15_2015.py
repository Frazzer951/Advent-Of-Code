import pytest

from adventofcode.year_2015.day_15_2015 import Ingredient, Recipe, part_one, part_two


def test_part_one():
    assert (
        part_one(
            [
                "Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8",
                "Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3",
            ]
        )
        == 62842880
    )


def test_part_two():
    assert (
        part_two(
            [
                "Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8",
                "Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3",
            ]
        )
        == 57600000
    )


@pytest.mark.parametrize(
    ["butterscotch", "cinnamon", "attribute", "expected"],
    [
        (44, 56, "capacity", 68),
        (44, 56, "durability", 80),
        (44, 56, "flavor", 152),
        (44, 56, "texture", 76),
        (40, 60, "calories", 500),
    ],
)
def test_recipe_properties(butterscotch, cinnamon, attribute, expected):
    recipe = Recipe()
    recipe.add_ingredient(Ingredient("Butterscotch", -1, -2, 6, 3, 8), butterscotch)
    recipe.add_ingredient(Ingredient("Cinnamon", 2, 3, -2, -1, 3), cinnamon)
    assert expected == getattr(recipe, attribute)
