from dataclasses import dataclass

from Options import PerGameCommonOptions, Toggle, DefaultOnToggle, OptionSet, Range

class Goal(OptionSet):
    """
    Select one or more goals you will have to complete to win the run. At least one is required.
    orb: Access to the Gully, the Orb, 3 Progressive Cooling Rods. Throw the orb in the pot.
    museum: Access to the Gully and the Museum Cluster, all of your Dumpster Item macguffins, the Belgium Waffle, 4 Progressive Mystical Dumbbells, 3 Progressive Cooling Rods. Throw the Belgium Waffle in the pot.
    fellowship: Access to the Gully, Beenies Ascension and the Fellowship of the Church of the Beenie, the GREENISH ABOMINATION, the Priestess, 3 Progressive Cooling Rods. Throw the GREENISH ABOMINATION in the pot.
    lugh: Access to the Gully, and all 4 Progressive Mystical Jewels. Jump into Lugh's hands at the Gully.
    """
    display_name = "Goal"
    valid_keys = ["orb", "museum", "fellowship", "lugh"]
    default = {"orb"}


class DumpsterItems(Range):
    """
    How many Dumpster Item macguffins you need to be able to complete your goal.
    This also determines how many dumpster items are needed to gain access to the Belgium Waffle in The Gully.
    """
    display_name = "Dumpster Items Required"
    range_start = 10
    range_end = 100
    default = 50
    
class DumpsterItemsTotal(Range):
    """
    How many Dumpster Items are added into the pool.
    This MUST be higher than the Dumpster Items required option. If it is not, it will be changed during
    generation to be lower.
    """
    display_name = "Dumpster Items Total"
    range_start = 10
    range_end = 100
    default = 75

class Eurosanity(Toggle):
    """
    Include the scattered Euro collectibles as randomizer locations.
    Adds 48 locations.
    """
    display_name = "Eurosanity"


class Gemsanity(DefaultOnToggle):
    """
    Include the Mystical Jewels locations as randomizer checks.
    Automatically enabled if is the Lugh goal is selected.
    Adds 4 locations.
    """
    display_name = "Jewelsanity"


class Hatsanity(DefaultOnToggle):
    """
    Include the hat locations as randomizer checks.
    Adds 8 locations.
    """
    display_name = "Hatsanity"


class LughQuestLocking(Toggle):
    """
    When enabled, Lugh will not accept items you bring to him unless you have been sent that specific item.
    Adds 4 progression items to the pool. Relevant items are:
    Cliffs of Moher -> da Water Zone: unregistered firearm
    Beenie HQ -> Howth: Funi Marketable Plushie
    Garden World -> Mikk Barge: Flowian
    The Desert -> da Dry Zone: Anti-Sads
    """
    display_name = "Lugh Quest Locking"


class TrapPercentage(Range):
    """
    The percent chance for each filler item to be a trap (Police Trap, Phone Ratio Trap) instead of Euros.
    Set to 0 to disable traps.
    """
    display_name = "Trap Percentage"
    range_start = 0
    range_end = 100
    default = 33
    

class RaccoonColorRando(Toggle):
    """
    When enabled, the color of Raccoon will be randomized every time you enter a new area.
    """
    display_name = "Raccoon Color Randomization"


@dataclass
class FuniRaccoonOptions(PerGameCommonOptions):
    eurosanity: Eurosanity
    gemsanity: Gemsanity
    hatsanity: Hatsanity
    goal: Goal
    dumpster_items: DumpsterItems
    dumpster_items_total: DumpsterItemsTotal
    lugh_quest_locking: LughQuestLocking
    trap_percentage: TrapPercentage
    color_rando: RaccoonColorRando
