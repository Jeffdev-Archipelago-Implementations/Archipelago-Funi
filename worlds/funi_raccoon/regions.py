from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region
from rule_builder.rules import Has, HasAny, HasAll, CanReachRegion, OptionFilter, CanReachLocation

from .data import ItemNames
from .rules import EXIT_GYM_ROOM_RULE, OutOfLogic, GOOD_VEHICLES_AND_FORK_RULE
from .items import VEHICLES, GOOD_VEHICLES, DUMPSTER_VEHICLES
from .options import LughQuestLocking

if TYPE_CHECKING:
    from .world import FuniRaccoonWorld

AREA_REGIONS = [
    "Dumpster",
    
    "Rackheath Cluster", # Sphere 1 starting cluster
    "Rackheath",
    
    "Norwich Cluster",
    "Norwich",
    "HAT STORE",
    "Chicken Farm",
    "Behrman Speedway",
    "Cliffs of Moher",
    "Fellowship of the Church of the Beenie",
    "da Water Zone",
    
    "Gym Cluster",
    "Behrman Gymnasium",
    "Cleaners",
    "Tyre World",
    
    "Museum Cluster",
    "Museum",
    "Chamber",
    
    "RCS Cluster",
    "Raccoon Central Station",
    "The Pão de Açucar (Brazil)",
    
    "Beenie HQ Cluster",
    "Beenie HQ",
    "Fields",
    "Underground Metro",
    "Fish Vore",
    "Howth",
    
    "Factory Cluster",
    "Beenie Factory",
    "The Process",
    "THE MACHINE",
    "Goo Office",
    "Beenies Ascension",
    "Patrick's Secret Place",
    
    "Village Cluster",
    "Blimbo Village",
    "Driving Test",
    "Cricket Field",
    "Petrol Station",
    "the forest",
    "Bildal Mines",
    "Garden World",
    "Mikk Barge",
    
    "Trasco Cluster",
    "Trasco Carpark",
    "FRIDGE WORLD",
    
    "City Cluster",
    "Blimbo City",
    "Pub",
    "PURGATORY",
    "The Forklift Problem",
    "BLMB Reactor Core",
    
    "Canyon Cluster",
    "Canyon",
    "Pharmacy",
    "The Gully",
    
    "Wastes Cluster",
    "Municipal Wastes",
    "Plimbo's Mind",
    
    "Desert Cluster",
    "The Desert",
    "The Well of Knowledge",
    "Cliffs of Nowher",
    "da Dry Zone",
]

# The dumpster locations need their own regions so we can attach connections to all the places they can be
DUMPSTER_REGIONS = [item.value for item in ItemNames]
ALL_REGIONS = AREA_REGIONS + DUMPSTER_REGIONS


def create_and_connect_regions(world: FuniRaccoonWorld) -> None:
    regions = {name: Region(name, world.player, world.multiworld) for name in ALL_REGIONS}
    world.multiworld.regions += regions.values()

    def connect(from_name: str, to_name: str, rule=None) -> None:
        world.create_entrance(regions[from_name], regions[to_name], rule)

    ## Dumpster misc.
    connect("Dumpster", ItemNames.TONY_ENGINE.value, Has("Tony Vehicle"))
    connect("Dumpster", ItemNames.MONITOR.value)
    connect("Dumpster", ItemNames.TOASTIE.value, HasAny(*VEHICLES) & Has("Car Toaster Upgrade")) # Toastie spawns from a fully charged toaster jump

    ## Rackheath Cluster
    connect("Rackheath Cluster", "Dumpster")
    connect("Dumpster", "Rackheath Cluster")
    connect("Rackheath Cluster", "Rackheath")
    connect("Rackheath", ItemNames.TOASTIE.value, OutOfLogic("Toastie can be reached by launching off of the spinning car to the roofs"))
    connect("Rackheath", ItemNames.MONITOR.value)
    connect("Rackheath", ItemNames.TOASTER.value)
    connect("Rackheath", ItemNames.BRICK.value)
    connect("Rackheath", ItemNames.TV_REMOTE.value)
    connect("Rackheath", ItemNames.MOAI.value)
    connect("Rackheath", ItemNames.BOOK_STACK.value)
    
    ## Norwich Cluster
    connect("Dumpster", "Norwich Cluster", Has("Norwich Cluster"))
    connect("Norwich Cluster", "Norwich")
    connect("Norwich", ItemNames.LAMA.value)
    connect("Norwich", ItemNames.GYM.value)
    connect("Norwich", ItemNames.VENDING_MACHINE.value)
    connect("Norwich", ItemNames.BROB_ENERGY.value)
    connect("Norwich", ItemNames.GUN.value)
    connect("Norwich", ItemNames.COIN.value)
    connect("Norwich", ItemNames.CAT.value)
    connect("Norwich", ItemNames.TORCH.value)
    connect("Norwich", ItemNames.SIGN.value)
    connect("Norwich", ItemNames.CRACKHEAD.value)
    connect("Norwich", ItemNames.TOASTIE.value)
    connect("Norwich", ItemNames.FLOWER_BLIMBO.value)
    connect("Norwich", ItemNames.HINTBLO.value)
    
    connect("Norwich", "HAT STORE")
    connect("HAT STORE", ItemNames.TOASTIE.value)
    connect("HAT STORE", ItemNames.MR_HEEL.value)
    connect("HAT STORE", ItemNames.MS_HEEL.value)
    
    connect("Norwich", "Chicken Farm",
            Has("Brob Energy") |
            HasAny(*VEHICLES) & Has("Car Boost Upgrade") |
            OutOfLogic("Chicken Farm accessible without Brob Energy"))
    connect("Chicken Farm", ItemNames.MOAI.value, Has(ItemNames.CHICKEN.value)) # Chicken is required logically to take anything out of this area
    connect("Chicken Farm", ItemNames.TOASTIE.value, Has(ItemNames.CHICKEN.value))
    connect("Chicken Farm", ItemNames.CHICKEN.value, Has(ItemNames.CHICKEN.value))
    
    connect("Norwich", "Behrman Speedway", Has("Progressive Mystical Dumbbell", count=4))
    connect("Behrman Speedway", ItemNames.VENDING_MACHINE.value)
    connect("Behrman Speedway", ItemNames.BROB_ENERGY.value)
    connect("Behrman Speedway", ItemNames.CRACKHEAD.value)
    
    connect("Norwich", "Fellowship of the Church of the Beenie", CanReachRegion("Beenies Ascension"))
    connect("The Desert", "Fellowship of the Church of the Beenie", CanReachRegion("Beenies Ascension")) # Alternate entrance to the Fellowship
    connect("Fellowship of the Church of the Beenie", ItemNames.BEENIE_STATUE.value)
    connect("Fellowship of the Church of the Beenie", ItemNames.PRIESTESS.value)
    connect("Fellowship of the Church of the Beenie", ItemNames.GREENIE.value)
    connect("Fellowship of the Church of the Beenie", ItemNames.FOLDING_CHAIR.value)
    
    connect("Norwich", "Cliffs of Moher")
    
    connect("Cliffs of Moher", "da Water Zone",
            Has(ItemNames.GUN.value,
            options=[OptionFilter(LughQuestLocking, LughQuestLocking.option_true)],
            filtered_resolution=True))
    connect("da Water Zone", ItemNames.MOAI.value)
    connect("da Water Zone", ItemNames.GIZMO_CAT.value)
    connect("da Water Zone", ItemNames.FAN.value)
    # Have to hold crisp and bring to da Water Zone to be able to get
    connect("da Water Zone", ItemNames.UNDYING_LOVE.value, 
            CanReachLocation(f"Store {ItemNames.CRISP.value}", parent_region_name=ItemNames.CRISP.value))
    
    ## Gym Cluster
    connect("Dumpster", "Gym Cluster", Has("Gym Cluster"))
    
    connect("Gym Cluster", "Behrman Gymnasium")
    connect("Behrman Gymnasium", ItemNames.MOAI.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.FUN_BELLS.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.VENDING_MACHINE.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.BROB_ENERGY.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.COIN.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.RADIO.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.CONCRETE_CAT.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.CAMERA.value, EXIT_GYM_ROOM_RULE)
    connect("Behrman Gymnasium", ItemNames.PARACETAMOL.value)
    
    connect("Behrman Gymnasium", "Cleaners", EXIT_GYM_ROOM_RULE)
    connect("Cleaners", ItemNames.WASHING_MACHINE.value, CanReachRegion("Norwich")) # Can't leave this area without Norwich Cluster!
    
    connect("Behrman Gymnasium", "Tyre World", EXIT_GYM_ROOM_RULE)
    connect("Tyre World", ItemNames.TYRE.value)
    connect("Tyre World", ItemNames.PAPA_TYRE.value)
    connect("Tyre World", ItemNames.SMOKER.value)
    connect("Tyre World", ItemNames.BROKEN_TRUCK.value)
    
    ## Museum Cluster
    connect("Dumpster", "Museum Cluster", Has("Museum Cluster"))
    connect("Museum Cluster", "Museum")
    connect("Museum", ItemNames.LOGAN_LEFT.value)
    connect("Museum", ItemNames.LOGAN_RIGHT.value)
    connect("Museum", ItemNames.BROKEN_TRUCK.value)
    connect("Museum", ItemNames.FRIEND_MARTIN.value)
    connect("Museum", ItemNames.BARREL.value)
    connect("Museum", ItemNames.PAWN.value)
    connect("Museum", ItemNames.ROOK.value)
    connect("Museum", ItemNames.BISHOP.value)
    connect("Museum", ItemNames.QUEEN.value)
    connect("Museum", ItemNames.KING.value)
    connect("Museum", ItemNames.SPOONSWEET.value)
    connect("Museum", ItemNames.WRIKS_CELLAR.value)
    connect("Museum", ItemNames.FUNI_RACCOON.value)
    
    connect("Museum", "Chamber")
    connect("Beenie HQ", "Chamber") # Alternate entrance through Beenie HQ
    connect("Chamber", ItemNames.MICHI_CAT.value, CanReachRegion("Beenie HQ")) # Must be able to get out of the chamber to store
    
    ## RCS Cluster
    connect("Dumpster", "RCS Cluster", Has("RCS Cluster"))
    connect("RCS Cluster", "Raccoon Central Station")
    connect("Raccoon Central Station", ItemNames.MOAI.value, CanReachRegion("da Water Zone"))
    connect("Raccoon Central Station", ItemNames.FUNI_RACCOON_GAME_CD.value, CanReachRegion("Blimbo City") & GOOD_VEHICLES_AND_FORK_RULE) # No longer has an act 4 requirement, however does require city cluster and vehicle to farm euros
    connect("Raccoon Central Station", ItemNames.CRAYON.value, CanReachRegion("Trasco Carpark"))
    connect("Raccoon Central Station", ItemNames.PATRICK_OHARA.value, CanReachRegion("Blimbo City"))
    connect("Raccoon Central Station", ItemNames.TOASTIE.value)
    connect("Raccoon Central Station", ItemNames.FLOWER_BLIMBO.value, CanReachRegion("Norwich"))
    connect("Raccoon Central Station", ItemNames.BENCH.value)
    connect("Raccoon Central Station", ItemNames.MANHOLE_COVER.value)
    connect("Raccoon Central Station", ItemNames.OLD_STATION_SIGN.value)
    connect("Raccoon Central Station", ItemNames.WARNING_SIGN.value)
    connect("Raccoon Central Station", ItemNames.TRAIN_SIGN.value)
    
    connect("Raccoon Central Station", "The Pão de Açucar (Brazil)")
    connect("The Pão de Açucar (Brazil)", ItemNames.MOAI.value)
    connect("The Pão de Açucar (Brazil)", ItemNames.GUN.value)
    connect("The Pão de Açucar (Brazil)", ItemNames.TOASTIE.value)
    connect("The Pão de Açucar (Brazil)", ItemNames.FRIDGE.value)
    connect("The Pão de Açucar (Brazil)", ItemNames.BRAZIL_KNIGHT.value)
    connect("The Pão de Açucar (Brazil)", ItemNames.REAL_FOOTBALL.value)
    connect("The Pão de Açucar (Brazil)", ItemNames.DOGGY.value)
    
    ## Beenie HQ Cluster
    connect("Dumpster", "Beenie HQ Cluster", Has("Beenie HQ Cluster"))
    
    toaster_lake_rule = CanReachRegion("THE MACHINE") | OutOfLogic("Throw toaster in the lake to go in the lake")
    
    connect("Beenie HQ Cluster", "Beenie HQ")
    connect("Beenie HQ", ItemNames.CRACKHEAD.value)
    connect("Beenie HQ", ItemNames.TOASTER.value)
    connect("Beenie HQ", ItemNames.BEENIE.value) # TODO: MAKE THIS ALWAYS HAVE A REGULAR BEENIE AVAILABLE EVEN AFTER THE MACHINE
    connect("Beenie HQ", ItemNames.FUNI_MARKETABLE_PLUSHIE.value, CanReachRegion("THE MACHINE"))
    connect("Beenie HQ", ItemNames.BEENIE_FACTORY_SIGN.value, CanReachRegion("THE MACHINE"))
    connect("Beenie HQ", ItemNames.CRAYON.value)
    connect("Beenie HQ", ItemNames.LETTER_B.value, toaster_lake_rule)
    connect("Beenie HQ", ItemNames.TOASTIE.value, CanReachRegion("THE MACHINE"))
    connect("Beenie HQ", ItemNames.BRICK.value)
    connect("Beenie HQ", ItemNames.BEACH_BALL.value)
    connect("Beenie HQ", ItemNames.BOOK_STACK.value)
    connect("Beenie HQ", ItemNames.FISH.value, toaster_lake_rule)
    connect("Beenie HQ", ItemNames.LOGAN_LEFT.value, toaster_lake_rule)
    connect("Beenie HQ", ItemNames.LOGAN_RIGHT.value, toaster_lake_rule)
    connect("Beenie HQ", ItemNames.GOO.value, CanReachRegion("THE MACHINE"))
    connect("Beenie HQ", ItemNames.PATRICK_OHARA.value, CanReachRegion("THE MACHINE"))
    
    connect("Beenie HQ", "Fields", toaster_lake_rule)
    connect("Fields", ItemNames.FERAL_DOG.value)
    connect("Fields", ItemNames.WINDMILL.value)
    connect("Fields", ItemNames.TOASTIE.value)
    connect("Fields", ItemNames.CRISP.value)
    
    connect("Beenie HQ", "Underground Metro", toaster_lake_rule)
    connect("Underground Metro", ItemNames.VENDING_MACHINE.value)
    connect("Underground Metro", ItemNames.COIN.value)
    connect("Underground Metro", ItemNames.BROB_ENERGY.value)
    connect("Underground Metro", ItemNames.KEKSZ_CAT.value)
    connect("Underground Metro", ItemNames.PLIMBO.value)
    connect("Underground Metro", ItemNames.BENCH.value)
    
    connect("Beenie HQ", "Fish Vore")
    connect("The Well of Knowledge", "Fish Vore") # Alternate entrance through the well of knowledge in the desert
    connect("Fish Vore", ItemNames.PIRATE_1.value)
    connect("Fish Vore", ItemNames.PIRATE_2.value)
    connect("Fish Vore", ItemNames.PIRATE_3.value)
    
    connect("Beenie HQ", "Howth",
            Has(ItemNames.FUNI_MARKETABLE_PLUSHIE.value,
            options=[OptionFilter(LughQuestLocking, LughQuestLocking.option_true)],
            filtered_resolution=True) & CanReachRegion("THE MACHINE") & Has("Progressive Mystical Dumbbell", count=2))
    connect("Howth", ItemNames.MOAI.value)
    connect("Howth", ItemNames.STREET_LIGHT.value)
    connect("Howth", ItemNames.SMOKER.value)
    connect("Howth", ItemNames.KETTLE_BLIMBO.value)
    
    ## Factory Cluster
    connect("Dumpster", "Factory Cluster", Has("Factory Cluster"))
    
    connect("Factory Cluster", "Beenie Factory") # TODO: ADD A DUMPSTER INTO THE STARTING AREA OF THIS
    connect("Beenie Factory", ItemNames.BEENIE_BOX.value)
    connect("Beenie Factory", ItemNames.GOO.value)
    connect("Beenie Factory", ItemNames.BEENIE.value)
    connect("Beenie Factory", ItemNames.TOASTIE.value, Has(ItemNames.GOO.value))
    connect("Beenie Factory", ItemNames.PLIMBO.value, Has(ItemNames.GOO.value))
    
    connect("Beenie Factory", "The Process", Has(ItemNames.GOO.value)) # TODO: SPAWN BOTH BEENIES AND FUNI PLUSHIES AFTER THE MACHINE
    connect("The Process", "Beenie Factory") # Can go backwards back to this area through Blimbo City -> Goo Office
    connect("The Process", ItemNames.BUISNESS_MAN.value)
    connect("The Process", ItemNames.BEENIE.value)
    connect("The Process", ItemNames.CRAYON.value, Has(ItemNames.GOO.value))
    connect("The Process", ItemNames.MICROWAVE.value, Has(ItemNames.GOO.value))
    connect("The Process", ItemNames.GOO.value)
    connect("The Process", ItemNames.TOASTIE.value, Has(ItemNames.GOO.value))
    connect("The Process", ItemNames.GOLDEN_MONKEY.value, Has(ItemNames.GOO.value))
    connect("The Process", ItemNames.FLOWER.value, CanReachLocation(f"Store {ItemNames.BEENIE.value}", parent_region_name=ItemNames.BEENIE.value))
    connect("The Process", ItemNames.FUNI_MARKETABLE_PLUSHIE.value, CanReachRegion("THE MACHINE"))
    
    connect("The Process", "THE MACHINE", Has(ItemNames.GOO.value))
    connect("THE MACHINE", ItemNames.GOO.value)
    connect("THE MACHINE", ItemNames.CANDLE.value)
    connect("THE MACHINE", ItemNames.BEENIE.value)
    connect("THE MACHINE", ItemNames.BEENIE_STATUE.value)
    connect("THE MACHINE", ItemNames.BEENIE_SAVES_THE_KIDS.value)
    
    connect("The Process", "Goo Office")
    connect("Goo Office", "The Process")
    connect("Goo Office", ItemNames.BUISNESS_MAN.value)
    connect("Goo Office", ItemNames.MONITOR.value)
    connect("Goo Office", ItemNames.GOO.value)
    connect("Goo Office", ItemNames.FAN.value)
    connect("Goo Office", ItemNames.DIVIDER.value)
    connect("Goo Office", ItemNames.OFFICE_CHAIR.value)
    connect("Goo Office", ItemNames.OFFICE_DESK.value)
    connect("Goo Office", ItemNames.GOO_MACHINE.value)
    
    connect("THE MACHINE", "Beenies Ascension")
    connect("Beenies Ascension", ItemNames.PRIESTESS.value) # TODO: PRIESTESS DESPAWNS AFTER TALKING TO HER, CHANGE THIS
    
    connect("The Process", "Patrick's Secret Place")
    connect("Patrick's Secret Place", ItemNames.PATRICK_OHARA.value)
    
    ## Village Cluster
    connect("Dumpster", "Village Cluster", Has("Village Cluster"))
    
    connect("Village Cluster", "Blimbo Village")
    connect("Blimbo Village", ItemNames.MOAI.value)
    connect("Blimbo Village", ItemNames.MINES_KEY.value, Has("Progressive Mystical Dumbbell", count=2) | (HasAny(*VEHICLES) & OutOfLogic("Can move Patrick O'Hara out of the cow pen with a vehicle")))
    connect("Blimbo Village", ItemNames.CONSTRUCTION_SIGN.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo Village", ItemNames.CONSTRUCTION_SIGN_SPIN.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo Village", ItemNames.TOASTIE.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo Village", ItemNames.CRACKHEAD.value)
    connect("Blimbo Village", ItemNames.WINDMILL.value)
    connect("Blimbo Village", ItemNames.PATRICK_OHARA.value)
    connect("Blimbo Village", ItemNames.BLIMBO_SIGN.value)
    connect("Blimbo Village", ItemNames.OUGHAM_STONE.value)
    connect("Blimbo Village", ItemNames.COW.value)
    connect("Blimbo Village", ItemNames.PLIMBO.value)
    connect("Blimbo Village", ItemNames.CHEESE.value)
    connect("Blimbo Village", ItemNames.GAS_DRUM.value)
    connect("Blimbo Village", ItemNames.DOOR.value)
    
    connect("Blimbo Village", "Driving Test", HasAny(*VEHICLES))
    connect("Driving Test", ItemNames.BRICK.value)
    
    connect("Driving Test", "Cricket Field")
    connect("Cricket Field", ItemNames.MOAI.value)
    connect("Cricket Field", ItemNames.CRICKET_BAT.value)
    connect("Cricket Field", ItemNames.CRICKET.value)
    
    connect("Blimbo Village", "Petrol Station", CanReachLocation(f"Store {ItemNames.DOOR.value}", parent_region_name=ItemNames.DOOR.value) | HasAny(*DUMPSTER_VEHICLES))
    connect("Petrol Station", ItemNames.GACHA_MACHINE.value)
    connect("Petrol Station", ItemNames.BURGAR.value, HasAny(*DUMPSTER_VEHICLES)) # TODO: ADD THIS INTO THE MOD, DOESN'T HAVE AN ID
    connect("Petrol Station", ItemNames.GUN.value)
    connect("Petrol Station", ItemNames.BEENIE_BOX.value)
    connect("Petrol Station", ItemNames.PLIMBO.value)
    connect("Petrol Station", ItemNames.GAS_DRUM.value)
    connect("Petrol Station", ItemNames.COFFEE_SHOP.value)
    connect("Petrol Station", ItemNames.KETTLE_BLIMBO.value)
    connect("Petrol Station", ItemNames.BENCH.value)
    connect("Petrol Station", ItemNames.KNIFE.value)
    connect("Petrol Station", ItemNames.BOMB.value)
    connect("Petrol Station", ItemNames.GAS_PUMPO.value)
    connect("Petrol Station", ItemNames.BINOCULBLO.value)
    connect("Petrol Station", ItemNames.POLICE_CAR.value)
    connect("Petrol Station", ItemNames.OUTDOOR_CHAIR.value)
    connect("Petrol Station", ItemNames.LIGHTNING_ROD.value)
    
    connect("Blimbo Village", "the forest")
    connect("the forest", ItemNames.HERMIT_CAN.value)
    connect("the forest", ItemNames.BARREL.value)
    
    connect("Blimbo Village", "Bildal Mines", Has(ItemNames.MINES_KEY.value) | OutOfLogic("Mines can be clipped into without Old Ass Rusty Ass Key"))
    connect("Bildal Mines", ItemNames.BOINGLER_CAT.value)
    connect("Bildal Mines", ItemNames.PICKAXE.value)
    connect("Bildal Mines", ItemNames.PATRICK_OHARA.value)
    connect("Bildal Mines", ItemNames.BROKEN_WALL.value, Has(ItemNames.PICKAXE.value))
    connect("Bildal Mines", ItemNames.MICHI_CAT.value, Has(ItemNames.PICKAXE.value))
    
    connect("Bildal Mines", "Garden World", Has(ItemNames.PICKAXE.value))
    connect("Garden World", ItemNames.LOGAN_LEFT.value)
    connect("Garden World", ItemNames.LOGAN_RIGHT.value)
    connect("Garden World", ItemNames.PATRICK_OHARA.value)
    connect("Garden World", ItemNames.FLOWIAN.value)
    connect("Garden World", ItemNames.RADIO_BLIMBO.value)
    connect("Garden World", ItemNames.PAWN.value)
    connect("Garden World", ItemNames.ROOK.value)
    connect("Garden World", ItemNames.BISHOP.value)
    connect("Garden World", ItemNames.QUEEN.value)
    connect("Garden World", ItemNames.KING.value)
    
    connect("Garden World", "Mikk Barge",
        Has(ItemNames.FLOWIAN.value,
        options=[OptionFilter(LughQuestLocking, LughQuestLocking.option_true)],
        filtered_resolution=True) & Has("Progressive Mystical Dumbbell", count=2))
    connect("Mikk Barge", ItemNames.FISH.value)
    connect("Mikk Barge", ItemNames.MIKK_MASSIVE.value)
    
    ## Trasco Cluster
    connect("Dumpster", "Trasco Cluster", Has("Trasco Cluster"))
    connect("Trasco Cluster", "Trasco Carpark")
    connect("Trasco Carpark", "Blimbo City")
    connect("Trasco Carpark", ItemNames.MOAI.value)
    connect("Trasco Carpark", ItemNames.STREET_LIGHT.value)
    connect("Trasco Carpark", ItemNames.RADIO.value)
    connect("Trasco Carpark", ItemNames.CRAYON.value)
    connect("Trasco Carpark", ItemNames.CHEESE.value)
    connect("Trasco Carpark", ItemNames.TROLLEY.value)
    connect("Trasco Carpark", ItemNames.TRASCO_SIGN.value)
    connect("Trasco Carpark", ItemNames.FRIDGE.value)
    connect("Trasco Carpark", ItemNames.FRIDGE_KEY.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Trasco Carpark", ItemNames.CONSTRUCTION_SIGN.value, GOOD_VEHICLES_AND_FORK_RULE | CanReachRegion("Blimbo City"))
    connect("Trasco Carpark", ItemNames.CONSTRUCTION_SIGN_SPIN.value, GOOD_VEHICLES_AND_FORK_RULE | CanReachRegion("Blimbo City"))
    connect("Trasco Carpark", ItemNames.OUGHAM_STONE.value, GOOD_VEHICLES_AND_FORK_RULE | CanReachRegion("Blimbo City"))
    connect("Trasco Carpark", ItemNames.TOASTIE.value, GOOD_VEHICLES_AND_FORK_RULE & Has("Car Boost Upgrade"))
    connect("Trasco Carpark", ItemNames.TORCH.value, GOOD_VEHICLES_AND_FORK_RULE & Has("Car Boost Upgrade")) # Piss Shrine
    connect("Trasco Carpark", ItemNames.CD_PLAYER.value,
            GOOD_VEHICLES_AND_FORK_RULE & (Has("Car Boost Upgrade") | OutOfLogic("CD Player storeable without Car Boost Upgrade"))) # Piss Shrine
    
    connect("Trasco Carpark", "FRIDGE WORLD", HasAny(*VEHICLES) & Has(ItemNames.FRIDGE_KEY.value))
    connect("FRIDGE WORLD", ItemNames.MILK_KLUBNIKA.value)
    
    ## City Cluster
    connect("Dumpster", "City Cluster", Has("City Cluster"))
    connect("City Cluster", "Blimbo City")
    connect("Blimbo City", "Goo Office") # Alternate entrance into Goo Office
    connect("Blimbo City", ItemNames.STREET_LIGHT.value)
    connect("Blimbo City", ItemNames.BEENIE_STATUE.value)
    connect("Blimbo City", ItemNames.COFFEE_SHOP.value)
    connect("Blimbo City", ItemNames.KETTLE_BLIMBO.value)
    connect("Blimbo City", ItemNames.RADIATOR_BLIMBO.value)
    connect("Blimbo City", ItemNames.FLOWER_BLIMBO.value)
    connect("Blimbo City", ItemNames.BLIMBO_CITY_SIGN.value)
    connect("Blimbo City", ItemNames.BENCH.value)
    connect("Blimbo City", ItemNames.EVIL_RACCOON.value)
    connect("Blimbo City", ItemNames.NAKED_FELLA.value)
    connect("Blimbo City", ItemNames.BIN.value)
    connect("Blimbo City", ItemNames.FONE_BLIMBO.value)
    connect("Blimbo City", ItemNames.MOAI.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.CRAYON.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.PLIMBO.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.SMOKER.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.CHEESE.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.COFFEE_CUP.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.FRIEND_MARTIN.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.KNIFE.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.SUITCASE.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.PATRICK_O_BOBBLE.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.DICEBLO.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.TITO.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.APPLE.value, HasAny("Kei Truck Vehicle", "Tony Vehicle")) # This requires dumpster vehicles but not fork
    connect("Blimbo City", ItemNames.BELL.value, GOOD_VEHICLES_AND_FORK_RULE & HasAny("Car Toaster Upgrade", "Car Boost Upgrade"))
    connect("Blimbo City", ItemNames.YOLKY.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Blimbo City", ItemNames.TOASTIE.value, GOOD_VEHICLES_AND_FORK_RULE & Has("Car Boost Upgrade"))
    
    connect("Blimbo City", "Pub")
    connect("Pub", ItemNames.PINT.value)
    
    connect("Blimbo City", "PURGATORY")
    connect("PURGATORY", ItemNames.BUISNESS_MAN.value)
    connect("PURGATORY", ItemNames.MY_FAVORITE_CHAIR.value)
    
    connect("Blimbo City", "The Forklift Problem", GOOD_VEHICLES_AND_FORK_RULE)
    connect("The Forklift Problem", ItemNames.BRICK.value)
    connect("The Forklift Problem", ItemNames.ROBIN.value)
    
    connect("Blimbo City", "BLMB Reactor Core", GOOD_VEHICLES_AND_FORK_RULE)
    connect("BLMB Reactor Core", ItemNames.DEMON_CORE.value)
    connect("BLMB Reactor Core", ItemNames.RADIO_BLIMBO.value, (GOOD_VEHICLES_AND_FORK_RULE & Has("Car Toaster Upgrade")) | Has(ItemNames.GOO.value))
    connect("BLMB Reactor Core", ItemNames.COOLING_ROD.value)
    connect("BLMB Reactor Core", ItemNames.WARNING_BLIMBO.value)
    
    ## Canyon Cluster
    connect("Dumpster", "Canyon Cluster", Has("Canyon Cluster"))

    canyon_height_rule = GOOD_VEHICLES_AND_FORK_RULE | \
                         (CanReachLocation(f"Store {ItemNames.GOO.value}", parent_region_name=ItemNames.GOO.value) & Has(ItemNames.GOO.value)) | \
                         (CanReachLocation(f"Store {ItemNames.BUTTERFLY.value}", parent_region_name=ItemNames.BUTTERFLY.value) & Has(ItemNames.BUTTERFLY.value)) | \
                         (CanReachLocation(f"Store {ItemNames.CHICKEN.value}", parent_region_name=ItemNames.CHICKEN.value) & Has(ItemNames.CHICKEN.value))

    connect("Canyon Cluster", "Canyon")
    connect("Canyon", ItemNames.SIGN.value)
    connect("Canyon", ItemNames.GOO.value, canyon_height_rule)
    connect("Canyon", ItemNames.FONE_BLIMBO.value)
    connect("Canyon", ItemNames.BEENIE_STATUE.value)
    connect("Canyon", ItemNames.TOASTIE.value, GOOD_VEHICLES_AND_FORK_RULE & Has("Car Boost Upgrade"))
    connect("Canyon", ItemNames.GAS_DRUM.value)
    connect("Canyon", ItemNames.FLOWER_BLIMBO.value)
    connect("Canyon", ItemNames.BLIMBO_CITY_SIGN.value)
    connect("Canyon", ItemNames.GAS_PUMPO.value)
    connect("Canyon", ItemNames.HERMIT_CAN.value)
    connect("Canyon", ItemNames.BARREL.value)
    connect("Canyon", ItemNames.BOOKBLO.value)
    connect("Canyon", ItemNames.CHEESE_WOMAN.value, canyon_height_rule)
    
    connect("Canyon", "Pharmacy", canyon_height_rule)
    connect("Pharmacy", ItemNames.PARACETAMOL.value)
    connect("Pharmacy", ItemNames.CRISP.value)
    connect("Pharmacy", ItemNames.ANTI_SADS.value)
    connect("Pharmacy", ItemNames.LEECHES.value)
    
    gully_items_rule = HasAny(*VEHICLES) & (
        Has("Progressive Cooling Rod", count=3))

    connect("Canyon", "The Gully")
    connect("The Gully", ItemNames.STREET_LIGHT.value)
    connect("The Gully", ItemNames.ORB.value, gully_items_rule & CanReachRegion("Blimbo City") & GOOD_VEHICLES_AND_FORK_RULE)
    connect("The Gully", ItemNames.WAFFLE.value, gully_items_rule & Has("Dumpster Item", count=world.options.dumpster_items.value))
    
    ## Wastes Cluster
    connect("Dumpster", "Wastes Cluster", Has("Wastes Cluster"))
    connect("Wastes Cluster", "Municipal Wastes")
    connect("Municipal Wastes", ItemNames.MOAI.value)
    connect("Municipal Wastes", ItemNames.STREET_LIGHT.value)
    connect("Municipal Wastes", ItemNames.APPLE.value, HasAny(*DUMPSTER_VEHICLES))
    connect("Municipal Wastes", ItemNames.BUISNESS_MAN.value)
    connect("Municipal Wastes", ItemNames.PLIMBO.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Municipal Wastes", ItemNames.FLOWER_BLIMBO.value)
    connect("Municipal Wastes", ItemNames.BENCH.value)
    connect("Municipal Wastes", ItemNames.FRIEND_MARTIN.value)
    connect("Municipal Wastes", ItemNames.KNIFE.value)
    connect("Municipal Wastes", ItemNames.BOMB.value)
    connect("Municipal Wastes", ItemNames.BELL.value, HasAll("Fork Vehicle", "Car Toaster Upgrade") | canyon_height_rule)
    connect("Municipal Wastes", ItemNames.PIANO.value)
    connect("Municipal Wastes", ItemNames.LLOYD.value)
    connect("Municipal Wastes", ItemNames.TRAIN_SIGN.value)
    connect("Municipal Wastes", ItemNames.BARREL.value)
    connect("Municipal Wastes", ItemNames.COOLING_ROD_PLIMBO.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Municipal Wastes", ItemNames.CHAIRAPIST.value, GOOD_VEHICLES_AND_FORK_RULE)
    connect("Municipal Wastes", ItemNames.PAWN.value)
    connect("Municipal Wastes", ItemNames.FAKE_GYM.value)
    
    connect("Municipal Wastes", "Plimbo's Mind", GOOD_VEHICLES_AND_FORK_RULE)
    connect("Plimbo's Mind", ItemNames.STREET_LIGHT.value)
    connect("Plimbo's Mind", ItemNames.PLIMBO.value)
    connect("Plimbo's Mind", ItemNames.KNIFE.value)
    connect("Plimbo's Mind", ItemNames.BARREL.value)
    
    ## Desert Cluster
    connect("Dumpster", "Desert Cluster", Has("Desert Cluster"))
    connect("Desert Cluster", "The Desert")
    connect("The Desert", ItemNames.MOAI.value)
    connect("The Desert", ItemNames.CHICKEN.value, HasAny(*DUMPSTER_VEHICLES))
    connect("The Desert", ItemNames.LAMA.value)
    connect("The Desert", ItemNames.BUISNESS_MAN.value)
    connect("The Desert", ItemNames.SIGN.value)
    connect("The Desert", ItemNames.CRACKHEAD.value)
    connect("The Desert", ItemNames.PIRATE_1.value)
    connect("The Desert", ItemNames.PIRATE_2.value)
    connect("The Desert", ItemNames.PIRATE_3.value)
    connect("The Desert", ItemNames.TOASTER.value)
    connect("The Desert", ItemNames.TOASTIE.value)
    connect("The Desert", ItemNames.PLIMBO.value, HasAny(*VEHICLES) & Has("Car Toaster Upgrade") & Has("Car Boost Upgrade"))
    connect("The Desert", ItemNames.TYRE.value)
    connect("The Desert", ItemNames.PAPA_TYRE.value)
    connect("The Desert", ItemNames.COFFEE_CUP.value)
    connect("The Desert", ItemNames.KETTLE_BLIMBO.value)
    connect("The Desert", ItemNames.POLICE_CAR.value)
    connect("The Desert", ItemNames.BARREL.value)
    connect("The Desert", ItemNames.FRIDGE.value)
    connect("The Desert", ItemNames.FRIDGLING.value)
    connect("The Desert", ItemNames.SNOWBALL.value)
    connect("The Desert", ItemNames.COOLING_ROD_FRIDGE_KING.value)
    
    connect("The Desert", "The Well of Knowledge")
    connect("The Well of Knowledge", ItemNames.HAZELNUT.value, CanReachRegion("Blimbo City") & GOOD_VEHICLES_AND_FORK_RULE)
    
    connect("The Desert", "Cliffs of Nowher")
    connect("Cliffs of Nowher", ItemNames.BUTTERFLY.value)
    connect("Cliffs of Nowher", ItemNames.LUGHLING.value, Has(ItemNames.BUTTERFLY.value))
    
    connect("The Desert", "da Dry Zone",
        Has(ItemNames.ANTI_SADS.value,
        options=[OptionFilter(LughQuestLocking, LughQuestLocking.option_true)],
        filtered_resolution=True) & Has("Canyon Cluster") & Has("Progressive Mystical Dumbbell", count=1))
    connect("da Dry Zone", ItemNames.DEMON_CORE.value)
