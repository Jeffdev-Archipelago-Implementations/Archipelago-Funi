from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification
from .data import ItemNames


if TYPE_CHECKING:
    from .world import FuniRaccoonWorld

ITEM_NAME_TO_ID = {
    "Dumpster Item":                    1,
    ItemNames.BROB_ENERGY.value:        2,
    ItemNames.GOO.value:                3,
    ItemNames.MINES_KEY.value:          4,
    ItemNames.FRIDGE_KEY.value:         5,
    ItemNames.PICKAXE.value:            6,
    ItemNames.ORB.value:                7,
    ItemNames.WAFFLE.value:             8,
    ItemNames.GREENIE.value:            9,
    ItemNames.PRIESTESS.value:          10,
    ItemNames.BUTTERFLY.value:          11,
    ItemNames.CHICKEN.value:            12,
    ItemNames.GUN.value:                13,
    ItemNames.FLOWIAN.value:            14,
    ItemNames.ANTI_SADS.value:          15,
    ItemNames.FUNI_MARKETABLE_PLUSHIE.value: 16,
    "Progressive Mystical Dumbbell":    17,
    "Progressive Mystical Jewel":       18,
    "Progressive Cooling Rod":          19,
    "Infinite 20 Euro Glitch":          20,
    
    "Car Radio Upgrade":                101,
    "Car Toaster Upgrade":              102,
    "Car Boost Upgrade":                103,   
    "Kei Truck Vehicle":                104,
    "Scooter Vehicle":                  105,
    "Tony Vehicle":                     106,
    "Fork Vehicle":                     107,
    "Horse Vehicle":                    108,
    "Trolly Vehicle":                   109,

    "Sun Hat":                          201,
    "Sombrero":                         202,
    "Top Hat":                          203,
    "Jester Hat":                       204,
    "Raccoon Hat":                      205,
    "Media Player Hat":                 206,
    "Fridge Crown":                     207,
    "Patty Hat":                        208,
    
    "10 Euro":                          301,
    "100 Euro":                         302,
    # TODO: Add some silly fillers?
    
    "Police Trap":                      401,
    "Phone Ratio Trap":                 402,
    "Yap Trap":                         403,
    # TODO: Add like 2 more traps?
    
    "Norwich Cluster":                  501,
    "Gym Cluster":                      502,
    "Museum Cluster":                   503,
    "RCS Cluster":                      504,
    "Beenie HQ Cluster":                505,
    "Factory Cluster":                  506,
    "Village Cluster":                  507,
    "Trasco Cluster":                   508,
    "City Cluster":                     509,
    "Canyon Cluster":                   510,
    "Wastes Cluster":                   511,
    "Desert Cluster":                   512
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Dumpster Item":                    ItemClassification.progression_deprioritized_skip_balancing,
    "Brob Energy":                      ItemClassification.progression,
    "Goo":                              ItemClassification.progression,
    "Old Ass Rusty Ass Key":            ItemClassification.progression,
    "Fridge Key":                       ItemClassification.progression,
    "Pickaxe":                          ItemClassification.progression,
    "Orb":                              ItemClassification.progression,
    "Belgium Waffle":                   ItemClassification.progression,
    "GREENISH ABOMINATION":             ItemClassification.progression,
    "Priestess":                        ItemClassification.progression,
    "Butterfly":                        ItemClassification.progression,
    "Chicken":                          ItemClassification.progression,
    
    # Only progression (and only in the pool) with Lugh Quest Locking on
    "unregistered firearm":             ItemClassification.filler,
    "Flowian":                          ItemClassification.filler,
    "Anti Sads":                        ItemClassification.filler,
    "Funi Marketable Plushie":          ItemClassification.filler,
    
    "Progressive Mystical Dumbbell":    ItemClassification.progression,
    "Progressive Mystical Jewel":       ItemClassification.filler,
    "Progressive Cooling Rod":          ItemClassification.progression,
    "Infinite 20 Euro Glitch":          ItemClassification.progression,
    
    "Car Radio Upgrade":                ItemClassification.filler,
    "Car Toaster Upgrade":              ItemClassification.progression,
    "Car Boost Upgrade":                ItemClassification.progression,
    "Kei Truck Vehicle":                ItemClassification.progression,
    "Scooter Vehicle":                  ItemClassification.progression,
    "Tony Vehicle":                     ItemClassification.progression,
    "Fork Vehicle":                     ItemClassification.progression,
    "Horse Vehicle":                    ItemClassification.progression,
    "Trolly Vehicle":                   ItemClassification.progression,
    
    "Sun Hat":                          ItemClassification.filler,
    "Sombrero":                         ItemClassification.filler,
    "Top Hat":                          ItemClassification.filler,
    "Jester Hat":                       ItemClassification.filler,
    "Raccoon Hat":                      ItemClassification.filler,
    "Media Player Hat":                 ItemClassification.filler,
    "Fridge Crown":                     ItemClassification.filler,
    "Patty Hat":                        ItemClassification.filler,

    "100 Euro":                         ItemClassification.filler,
    "10 Euro":                          ItemClassification.filler,
    
    "Police Trap":                      ItemClassification.trap,
    "Phone Ratio Trap":                 ItemClassification.trap,
    "Yap Trap":                         ItemClassification.trap,
    
    "Norwich Cluster":                  ItemClassification.progression,
    "Gym Cluster":                      ItemClassification.progression,
    "Museum Cluster":                   ItemClassification.progression,
    "RCS Cluster":                      ItemClassification.progression,
    "Beenie HQ Cluster":                ItemClassification.progression,
    "Factory Cluster":                  ItemClassification.progression,
    "Village Cluster":                  ItemClassification.progression,
    "Trasco Cluster":                   ItemClassification.progression,
    "City Cluster":                     ItemClassification.progression,
    "Canyon Cluster":                   ItemClassification.progression,
    "Wastes Cluster":                   ItemClassification.progression,
    "Desert Cluster":                   ItemClassification.progression,
}

LUGH_QUEST_ITEMS = [
    ItemNames.GUN.value,
    ItemNames.FLOWIAN.value,
    ItemNames.ANTI_SADS.value,
    ItemNames.FUNI_MARKETABLE_PLUSHIE.value,
]

TRAP_ITEMS = [
    "Police Trap", 
    "Phone Ratio Trap",
    "Yap Trap"
]

HATS = [
    "Sun Hat", 
    "Sombrero", 
    "Top Hat", 
    "Jester Hat",
    "Raccoon Hat", 
    "Media Player Hat", 
    "Fridge Crown", 
    "Patty Hat"
]

VEHICLES = [
    "Kei Truck Vehicle", 
    "Scooter Vehicle", 
    "Tony Vehicle", 
    "Fork Vehicle", 
    "Horse Vehicle",
    "Trolly Vehicle"
]

GOOD_VEHICLES = [
    "Kei Truck Vehicle",
    "Scooter Vehicle",
    "Tony Vehicle",
    "Horse Vehicle",
    "Trolly Vehicle"
]

DUMPSTER_VEHICLES = [
    "Kei Truck Vehicle",
    "Tony Vehicle",
    "Fork Vehicle"
]

ITEM_GROUPS: dict[str, list[str]] = {
    "Hats": HATS,
    "Euros": ["10 Euro", "100 Euro"],
    "Lugh Quest Items": LUGH_QUEST_ITEMS,
    "Vehicle Upgrades": ["Car Radio Upgrade", "Car Toaster Upgrade", "Car Boost Upgrade"],
    "Vehicles": VEHICLES,
    "Traps": TRAP_ITEMS,
}

def is_progression_item(world: FuniRaccoonWorld, name: str) -> bool:
    if name == "Progressive Mystical Jewel":
        return world.options.gemsanity and "lugh" in world.options.goal.value
    if world.options.lugh_quest_locking and name in LUGH_QUEST_ITEMS:
        return True
    return DEFAULT_ITEM_CLASSIFICATIONS[name] in (
        ItemClassification.progression,
        ItemClassification.progression_deprioritized_skip_balancing,
    )


class FuniRaccoonItem(Item):
    game = "Funi Raccoon Game"


def get_random_filler_item_name(world: FuniRaccoonWorld) -> str:
    if world.random.randint(1, 100) <= world.options.trap_percentage.value:
        return world.random.choice(TRAP_ITEMS)
    return "100 Euro" if world.random.randint(0, 9) == 0 else "10 Euro"


def create_item_with_correct_classification(world: FuniRaccoonWorld, name: str) -> FuniRaccoonItem:
    if "lugh" in world.options.goal.value and name == "Progressive Mystical Jewel":
        classification = ItemClassification.progression
    elif world.options.lugh_quest_locking and name in LUGH_QUEST_ITEMS:
        classification = ItemClassification.progression
    else:
        classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return FuniRaccoonItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: FuniRaccoonWorld) -> None:
    itempool: list[Item] = [
        world.create_item(name)
        for name in DEFAULT_ITEM_CLASSIFICATIONS
        if is_progression_item(world, name) and name not in ("Progressive Mystical Jewel", "Dumpster Item")
    ]

    required_dumpster_items = world.options.dumpster_items.value
    itempool += [world.create_item("Dumpster Item") for _ in range(required_dumpster_items)]
    itempool += [
        FuniRaccoonItem("Dumpster Item", ItemClassification.useful, ITEM_NAME_TO_ID["Dumpster Item"], world.player)
        for _ in range(world.options.dumpster_items_total.value - required_dumpster_items)
    ]
    itempool += [world.create_item("Progressive Cooling Rod") for _ in range(2)]
    itempool += [world.create_item("Progressive Mystical Dumbbell") for _ in range(3)]

    # Always include one of each hat when hat sanity is on.
    if world.options.hatsanity:
        itempool += [world.create_item(name) for name in HATS]

    if world.options.gemsanity and "lugh" in world.options.goal.value:
        itempool += [world.create_item("Progressive Mystical Jewel") for _ in range(4)]
        
    itempool.append(world.create_item("Car Radio Upgrade"))

    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_filler = number_of_unfilled_locations - len(itempool)
    itempool += [world.create_filler() for _ in range(needed_filler)]

    world.multiworld.itempool += itempool
