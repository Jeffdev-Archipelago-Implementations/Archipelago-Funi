from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, override

from BaseClasses import CollectionState
from NetUtils import JSONMessagePart
from rule_builder.rules import CanReachRegion, Has, HasAny, Rule, CanReachLocation, HasAll

from .items import GOOD_VEHICLES, VEHICLES, DUMPSTER_VEHICLES
from .locations import REGION_LOCATIONS
from .data import ItemNames


if TYPE_CHECKING:
    from .world import FuniRaccoonWorld


@dataclass
class OutOfLogic(Rule["FuniRaccoonWorld"], game="Funi Raccoon Game"):
    description: str

    class Resolved(Rule.Resolved):
        glitches_item_name: str
        player: int
        description: str
        skip_cache = True

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            return state.has(self.glitches_item_name, self.player)

        @override
        def item_dependencies(self):
            return {self.glitches_item_name: {id(self)}}

        @override
        def explain_json(self, state: CollectionState | None = None) -> list[JSONMessagePart]:
            if state is None:
                color = "magenta"
            else:
                color = "green" if self(state) else "salmon"
            return [
                {"type": "text", "text": "Trick: "},
                {"type": "color", "color": color, "text": self.description},
            ]

        @override
        def explain_str(self, state: CollectionState | None = None) -> str:
            return f"Trick: {self.description}"

    @override
    def _instantiate(self, world: "FuniRaccoonWorld") -> "OutOfLogic.Resolved":
        return OutOfLogic.Resolved(
            glitches_item_name=world.glitches_item_name,
            player=world.player,
            description=self.description,
        )

DUMPSTER_ITEMS = ["Dumpster Item"]
EXIT_GYM_ROOM_RULE = Has("Progressive Mystical Dumbbell", count=1) | (
    HasAny(*DUMPSTER_VEHICLES)) | (
    CanReachRegion("Norwich Cluster") & OutOfLogic("Can use Llama to get up out of first Gym room"))
GOOD_VEHICLES_AND_FORK_RULE = HasAny(*GOOD_VEHICLES) | HasAll("Fork Vehicle", "Car Boost Upgrade")

# TINY (weight 1) items have no requirement and are omitted.
# SMALL=1, MEDIUM=2, HEAVY=3, CHUNKY=4.
_DUMBBELL_REQUIREMENTS: dict[str, int] = {
    # SMALL (weight 2)
    f"Store {ItemNames.FUN_BELLS.value}":             1,
    f"Store {ItemNames.VENDING_MACHINE.value}":       1,
    f"Store {ItemNames.WASHING_MACHINE.value}":       1,
    f"Store {ItemNames.PARACETAMOL.value}":           1,
    f"Store {ItemNames.TORCH.value}":                 1,
    f"Store {ItemNames.SIGN.value}":                  1,
    f"Store {ItemNames.PIRATE_1.value}":              1,
    f"Store {ItemNames.PIRATE_2.value}":              1,
    f"Store {ItemNames.PIRATE_3.value}":              1,
    f"Store {ItemNames.FERAL_DOG.value}":             1,
    f"Store {ItemNames.BUISNESS_MAN.value}":          1,
    f"Store {ItemNames.BEENIE_STATUE.value}":         1,
    f"Store {ItemNames.CRISP.value}":                 1,
    f"Store {ItemNames.MY_FAVORITE_CHAIR.value}":     1,
    f"Store {ItemNames.BLIMBO_SIGN.value}":           1,
    f"Store {ItemNames.PAPA_TYRE.value}":             1,
    f"Store {ItemNames.BROKEN_TRUCK.value}":          1,
    f"Store {ItemNames.CHEESE.value}":                1,
    f"Store {ItemNames.TROLLEY.value}":               1,
    f"Store {ItemNames.FOLDING_CHAIR.value}":         1,
    f"Store {ItemNames.PICKAXE.value}":               1,
    f"Store {ItemNames.FONE_BLIMBO.value}":           1,
    f"Store {ItemNames.COFFEE_CUP.value}":            1,
    f"Store {ItemNames.PINT.value}":                  1,
    f"Store {ItemNames.CD_PLAYER.value}":             1,
    f"Store {ItemNames.ANTI_SADS.value}":             1,
    f"Store {ItemNames.OLD_STATION_SIGN.value}":      1,
    f"Store {ItemNames.WARNING_SIGN.value}":          1,
    f"Store {ItemNames.PRIESTESS.value}":             1,
    f"Store {ItemNames.BEENIE_SAVES_THE_KIDS.value}": 1,
    f"Store {ItemNames.MILK_KLUBNIKA.value}":         1,
    f"Store {ItemNames.WRIKS_CELLAR.value}":          1,
    f"Store {ItemNames.DOOR.value}":                  1,
    f"Store {ItemNames.GOO_MACHINE.value}":           1,
    f"Store {ItemNames.CHEESE_WOMAN.value}":          1,
    f"Store {ItemNames.OUTDOOR_CHAIR.value}":         1,
    # MEDIUM (weight 3)
    f"Store {ItemNames.CRACKHEAD.value}":             2,
    f"Store {ItemNames.PATRICK_OHARA.value}":         2,
    f"Store {ItemNames.MICROWAVE.value}":             2,
    f"Store {ItemNames.UNDYING_LOVE.value}":          2,
    f"Store {ItemNames.COW.value}":                   2,
    f"Store {ItemNames.GAS_DRUM.value}":              2,
    f"Store {ItemNames.SMOKER.value}":                2,
    f"Store {ItemNames.RADIATOR_BLIMBO.value}":       2,
    f"Store {ItemNames.BENCH.value}":                 2,
    f"Store {ItemNames.BIN.value}":                   2,
    f"Store {ItemNames.KNIFE.value}":                 2,
    f"Store {ItemNames.SUITCASE.value}":              2,
    f"Store {ItemNames.FLOWIAN.value}":               2,
    f"Store {ItemNames.BELL.value}":                  2,
    f"Store {ItemNames.DEMON_CORE.value}":            2,
    f"Store {ItemNames.GAS_PUMPO.value}":             2,
    f"Store {ItemNames.RADIO_BLIMBO.value}":          2,
    f"Store {ItemNames.MANHOLE_COVER.value}":         2,
    f"Store {ItemNames.HERMIT_CAN.value}":            2,
    f"Store {ItemNames.BARREL.value}":                2,
    f"Store {ItemNames.BOOKBLO.value}":               2,
    f"Store {ItemNames.FRIDGE.value}":                2,
    f"Store {ItemNames.FRIDGLING.value}":             2,
    f"Store {ItemNames.LEECHES.value}":               2,
    f"Store {ItemNames.CHAIRAPIST.value}":            2,
    f"Store {ItemNames.FAKE_GYM.value}":              2,
    f"Store {ItemNames.GOLDEN_MONKEY.value}":         2,
    f"Store {ItemNames.OFFICE_CHAIR.value}":          2,
    f"Store {ItemNames.OFFICE_DESK.value}":           2,
    f"Store {ItemNames.LIGHTNING_ROD.value}":         2,
    f"Store {ItemNames.ROBIN.value}":                 2,
    # HEAVY (weight 4)
    f"Store {ItemNames.WINDMILL.value}":              3,
    f"Store {ItemNames.OUGHAM_STONE.value}":          3,
    f"Store {ItemNames.COFFEE_SHOP.value}":           3,
    f"Store {ItemNames.POLICE_CAR.value}":            3,
    f"Store {ItemNames.TRASCO_SIGN.value}":           3,
    f"Store {ItemNames.MIKK_MASSIVE.value}":          3,
    f"Store {ItemNames.BEENIE_FACTORY_SIGN.value}":   3,
    # CHUNKY (weight 5)
    f"Store {ItemNames.GYM.value}":                   4,
    f"Store {ItemNames.WAFFLE.value}":                4,
    f"Store {ItemNames.FRIEND_MARTIN.value}":         4,
    f"Store {ItemNames.BLIMBO_CITY_SIGN.value}":      4,
}


def _goal_rule(world: FuniRaccoonWorld):
    goals = world.options.goal.value

    # Every goal finishes at the Gully
    gully_core_access = CanReachRegion("The Gully") & HasAny(*VEHICLES)
    all_cooling_rods = Has("Progressive Cooling Rod", 3)
    all_dumpster_items = Has("Dumpster Item", world.options.dumpster_items.value)
    orb_goal = all_cooling_rods & all_dumpster_items & Has(ItemNames.ORB.value) & gully_core_access
    museum_goal = all_cooling_rods & all_dumpster_items & Has(ItemNames.WAFFLE.value) & Has("Progressive Mystical Dumbbell", 4) & Has("Dumpster Item", world.options.dumpster_items.value) & CanReachRegion("Museum Cluster") & gully_core_access
    fellowship_goal = all_cooling_rods & all_dumpster_items & Has(ItemNames.PRIESTESS.value) & Has(ItemNames.GREENIE.value) & CanReachRegion(ItemNames.GREENIE.value) & gully_core_access
    lugh_goal = all_dumpster_items & Has("Progressive Mystical Jewel", 4) & CanReachRegion("The Gully") # Doesn't require reaching the core of the gully

    rules = []
    if "orb" in goals:
        rules.append(orb_goal)
    if "museum" in goals:
        rules.append(museum_goal)
    if "fellowship" in goals:
        rules.append(fellowship_goal)
    if "lugh" in goals:
        rules.append(lugh_goal)
    if not rules:
        return orb_goal
    result = rules[0]
    for r in rules[1:]:
        result = result & r
    return result

def set_all_rules(world: FuniRaccoonWorld) -> None:
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_location_rules(world: FuniRaccoonWorld) -> None:
    def rule(name: str, r) -> None:
        try:
            world.set_rule(world.get_location(name), r)
        except KeyError:
            return

    rule("Victory", _goal_rule(world))

    def weight(loc_name: str) -> Has:
        return Has("Progressive Mystical Dumbbell", _DUMBBELL_REQUIREMENTS[loc_name])

    # Dumbbell size rules for store locations (TINY items have no requirement).
    for loc_name in _DUMBBELL_REQUIREMENTS:
        rule(loc_name, weight(loc_name))

    # Fridge doesn't need any dumbbells if you get it from Brazil
    rule(f"Store {ItemNames.FRIDGE.value}", weight(f"Store {ItemNames.FRIDGE.value}") | CanReachRegion("The Pão de Açucar (Brazil)"))

    rule(f"Store {ItemNames.CRACKHEAD.value}", weight(f"Store {ItemNames.CRACKHEAD.value}")
         | CanReachRegion("The Desert") # Crackhead is broken already in the desert
         | OutOfLogic("Crack Head can be broken and stored without dumbbells"))

    for number in range(1, 7):
        rule(f"Desert: Euro in moai head pool {number}",
             HasAny(*GOOD_VEHICLES) & Has("Car Toaster Upgrade") & Has("Car Boost Upgrade"))

    for gym_euro in ("Gym: Euro on roof with vending machine", "Gym: Euro behind building",
                     "Gym: Euro on bee sign under clouds"):
        rule(gym_euro, EXIT_GYM_ROOM_RULE)

    # Gym Euro at end of train tracks requires Brob Energy, but can be reached out of logic without it
    rule("Gym: Euro at end of train tracks",
         EXIT_GYM_ROOM_RULE & (Has(ItemNames.BROB_ENERGY.value) | OutOfLogic("Accessible without Brob Energy")))

    # Behrman Speedway also needs 4 dumbbells, which is handled by its region
    rule("Complete Behrman Speedway in under 1 minute", Has(ItemNames.BROB_ENERGY.value))

    rule("Norwich: Euro at chicken farm island", Has(ItemNames.BROB_ENERGY.value))

    rule("Bildal Mines: Euro gold bar from pickaxe mining", Has(ItemNames.PICKAXE.value))

    # These need the Chicken to collect
    rule("Find Sombrero", Has(ItemNames.CHICKEN.value))
    rule("Chicken Farm: Euro on pillar", Has(ItemNames.CHICKEN.value))

    rule("Get 1000 Score with a Vehicle", HasAny(*VEHICLES))
    for score in (2000, 3000, 4000, 5000):
        rule(f"Get {score} Score with a Vehicle",
             HasAny(*VEHICLES) & HasAny("Car Boost Upgrade", "Car Toaster Upgrade"))

    for upgrade in ("Radio", "Toaster", "Boost"):
        rule(f"Purchase Car {upgrade} Upgrade", (CanReachRegion("Blimbo City") & GOOD_VEHICLES_AND_FORK_RULE))

    rule("Find Media Player Hat", GOOD_VEHICLES_AND_FORK_RULE)
    
def set_completion_condition(world: FuniRaccoonWorld) -> None:
    world.set_completion_rule(_goal_rule(world))
