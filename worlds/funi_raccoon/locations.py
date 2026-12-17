from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

from . import items
from .data import ItemIds, ItemNames

if TYPE_CHECKING:
    from .world import FuniRaccoonWorld
    
BASE_ID = 1000

LOCATION_NAME_TO_ID = {
    f"Store {ItemNames.MOAI.value}":                     BASE_ID + ItemIds.MOAI,
    f"Store {ItemNames.STREET_LIGHT.value}":             BASE_ID + ItemIds.STREET_LIGHT,
    f"Store {ItemNames.FUN_BELLS.value}":                BASE_ID + ItemIds.FUN_BELLS,
    f"Store {ItemNames.LAMA.value}":                     BASE_ID + ItemIds.LAMA,
    f"Store {ItemNames.GYM.value}":                      BASE_ID + ItemIds.GYM,
    f"Store {ItemNames.VENDING_MACHINE.value}":          BASE_ID + ItemIds.VENDING_MACHINE,
    f"Store {ItemNames.COIN.value}":                     BASE_ID + ItemIds.COIN,
    f"Store {ItemNames.RADIO.value}":                    BASE_ID + ItemIds.RADIO,
    f"Store {ItemNames.GUN.value}":                      BASE_ID + ItemIds.GUN,
    f"Store {ItemNames.CONSTRUCTION_SIGN.value}":        BASE_ID + ItemIds.CONSTRUCTION_SIGN,
    f"Store {ItemNames.CHICKEN.value}":                  BASE_ID + ItemIds.CHICKEN,
    f"Store {ItemNames.WASHING_MACHINE.value}":          BASE_ID + ItemIds.WASHING_MACHINE,
    f"Store {ItemNames.CAT.value}":                      BASE_ID + ItemIds.CAT,
    f"Store {ItemNames.BROB_ENERGY.value}":              BASE_ID + ItemIds.BROB_ENERGY,
    f"Store {ItemNames.BUISNESS_MAN.value}":             BASE_ID + ItemIds.BUISNESS_MAN,
    f"Store {ItemNames.CONCRETE_CAT.value}":             BASE_ID + ItemIds.CONCRETE_CAT,
    f"Store {ItemNames.GIZMO_CAT.value}":                BASE_ID + ItemIds.GIZMO_CAT,
    f"Store {ItemNames.KEKSZ_CAT.value}":                BASE_ID + ItemIds.KEKSZ_CAT,
    f"Store {ItemNames.MICHI_CAT.value}":                BASE_ID + ItemIds.MICHI_CAT,
    f"Store {ItemNames.BOINGLER_CAT.value}":             BASE_ID + ItemIds.BOINGLER_CAT,
    f"Store {ItemNames.PARACETAMOL.value}":              BASE_ID + ItemIds.PARACETAMOL,
    f"Store {ItemNames.TORCH.value}":                    BASE_ID + ItemIds.TORCH,
    f"Store {ItemNames.MONITOR.value}":                  BASE_ID + ItemIds.MONITOR,
    f"Store {ItemNames.SIGN.value}":                     BASE_ID + ItemIds.SIGN,
    f"Store {ItemNames.CRACKHEAD.value}":                BASE_ID + ItemIds.CRACKHEAD,
    f"Store {ItemNames.CRAYON.value}":                   BASE_ID + ItemIds.CRAYON,
    f"Store {ItemNames.CRICKET_BAT.value}":              BASE_ID + ItemIds.CRICKET_BAT,
    f"Store {ItemNames.PIRATE_1.value}":                 BASE_ID + ItemIds.PIRATE_1,
    f"Store {ItemNames.PIRATE_2.value}":                 BASE_ID + ItemIds.PIRATE_2,
    f"Store {ItemNames.PIRATE_3.value}":                 BASE_ID + ItemIds.PIRATE_3,
    f"Store {ItemNames.CONSTRUCTION_SIGN_SPIN.value}":   BASE_ID + ItemIds.CONSTRUCTION_SIGN_SPIN,
    f"Store {ItemNames.MICROWAVE.value}":                BASE_ID + ItemIds.MICROWAVE,
    f"Store {ItemNames.TOASTER.value}":                  BASE_ID + ItemIds.TOASTER,
    f"Store {ItemNames.LOGAN_LEFT.value}":               BASE_ID + ItemIds.LOGAN_LEFT,
    f"Store {ItemNames.LOGAN_RIGHT.value}":              BASE_ID + ItemIds.LOGAN_RIGHT,
    f"Store {ItemNames.FISH.value}":                     BASE_ID + ItemIds.FISH,
    f"Store {ItemNames.FERAL_DOG.value}":                BASE_ID + ItemIds.FERAL_DOG,
    f"Store {ItemNames.WINDMILL.value}":                 BASE_ID + ItemIds.WINDMILL,
    f"Store {ItemNames.BEENIE_BOX.value}":               BASE_ID + ItemIds.BEENIE_BOX,
    f"Store {ItemNames.GOO.value}":                      BASE_ID + ItemIds.GOO,
    f"Store {ItemNames.BEENIE.value}":                   BASE_ID + ItemIds.BEENIE,
    f"Store {ItemNames.FAN.value}":                      BASE_ID + ItemIds.FAN,
    f"Store {ItemNames.BEENIE_FACTORY_SIGN.value}":      BASE_ID + ItemIds.BEENIE_FACTORY_SIGN,
    f"Store {ItemNames.LETTER_B.value}":                 BASE_ID + ItemIds.LETTER_B,
    f"Store {ItemNames.BEENIE_STATUE.value}":            BASE_ID + ItemIds.BEENIE_STATUE,
    f"Store {ItemNames.CANDLE.value}":                   BASE_ID + ItemIds.CANDLE,
    f"Store {ItemNames.FUNI_MARKETABLE_PLUSHIE.value}":  BASE_ID + ItemIds.FUNI_MARKETABLE_PLUSHIE,
    f"Store {ItemNames.PATRICK_OHARA.value}":            BASE_ID + ItemIds.PATRICK_OHARA,
    f"Store {ItemNames.TOASTIE.value}":                  BASE_ID + ItemIds.TOASTIE,
    f"Store {ItemNames.CRISP.value}":                    BASE_ID + ItemIds.CRISP,
    f"Store {ItemNames.FLOWER.value}":                   BASE_ID + ItemIds.FLOWER,
    f"Store {ItemNames.DIVIDER.value}":                  BASE_ID + ItemIds.DIVIDER,
    f"Store {ItemNames.OFFICE_CHAIR.value}":             BASE_ID + ItemIds.OFFICE_CHAIR,
    f"Store {ItemNames.OFFICE_DESK.value}":              BASE_ID + ItemIds.OFFICE_DESK,
    f"Store {ItemNames.MY_FAVORITE_CHAIR.value}":        BASE_ID + ItemIds.MY_FAVORITE_CHAIR,
    f"Store {ItemNames.CRICKET.value}":                  BASE_ID + ItemIds.CRICKET,
    f"Store {ItemNames.UNDYING_LOVE.value}":             BASE_ID + ItemIds.UNDYING_LOVE,
    f"Store {ItemNames.BLIMBO_SIGN.value}":              BASE_ID + ItemIds.BLIMBO_SIGN,
    f"Store {ItemNames.OUGHAM_STONE.value}":             BASE_ID + ItemIds.OUGHAM_STONE,
    f"Store {ItemNames.COW.value}":                      BASE_ID + ItemIds.COW,
    f"Store {ItemNames.MINES_KEY.value}":                BASE_ID + ItemIds.MINES_KEY,
    f"Store {ItemNames.PLIMBO.value}":                   BASE_ID + ItemIds.PLIMBO,
    f"Store {ItemNames.FRIDGE_KEY.value}":               BASE_ID + ItemIds.FRIDGE_KEY,
    f"Store {ItemNames.TYRE.value}":                     BASE_ID + ItemIds.TYRE,
    f"Store {ItemNames.PAPA_TYRE.value}":                BASE_ID + ItemIds.PAPA_TYRE,
    f"Store {ItemNames.SMOKER.value}":                   BASE_ID + ItemIds.SMOKER,
    f"Store {ItemNames.BROKEN_TRUCK.value}":             BASE_ID + ItemIds.BROKEN_TRUCK,
    f"Store {ItemNames.CHEESE.value}":                   BASE_ID + ItemIds.CHEESE,
    f"Store {ItemNames.GAS_DRUM.value}":                 BASE_ID + ItemIds.GAS_DRUM,
    f"Store {ItemNames.COFFEE_SHOP.value}":              BASE_ID + ItemIds.COFFEE_SHOP,
    f"Store {ItemNames.TROLLEY.value}":                  BASE_ID + ItemIds.TROLLEY,
    f"Store {ItemNames.TRASCO_SIGN.value}":              BASE_ID + ItemIds.TRASCO_SIGN,
    f"Store {ItemNames.FOLDING_CHAIR.value}":            BASE_ID + ItemIds.FOLDING_CHAIR,
    f"Store {ItemNames.COOLING_ROD.value}":              BASE_ID + ItemIds.COOLING_ROD,
    f"Store {ItemNames.WARNING_BLIMBO.value}":           BASE_ID + ItemIds.WARNING_BLIMBO,
    f"Store {ItemNames.PICKAXE.value}":                  BASE_ID + ItemIds.PICKAXE,
    f"Store {ItemNames.BROKEN_WALL.value}":              BASE_ID + ItemIds.BROKEN_WALL,
    f"Store {ItemNames.FONE_BLIMBO.value}":              BASE_ID + ItemIds.FONE_BLIMBO,
    f"Store {ItemNames.COFFEE_CUP.value}":               BASE_ID + ItemIds.COFFEE_CUP,
    f"Store {ItemNames.KETTLE_BLIMBO.value}":            BASE_ID + ItemIds.KETTLE_BLIMBO,
    f"Store {ItemNames.RADIATOR_BLIMBO.value}":          BASE_ID + ItemIds.RADIATOR_BLIMBO,
    f"Store {ItemNames.FLOWER_BLIMBO.value}":            BASE_ID + ItemIds.FLOWER_BLIMBO,
    f"Store {ItemNames.BLIMBO_CITY_SIGN.value}":         BASE_ID + ItemIds.BLIMBO_CITY_SIGN,
    f"Store {ItemNames.BENCH.value}":                    BASE_ID + ItemIds.BENCH,
    f"Store {ItemNames.EVIL_RACCOON.value}":             BASE_ID + ItemIds.EVIL_RACCOON,
    f"Store {ItemNames.NAKED_FELLA.value}":              BASE_ID + ItemIds.NAKED_FELLA,
    f"Store {ItemNames.BIN.value}":                      BASE_ID + ItemIds.BIN,
    f"Store {ItemNames.FRIEND_MARTIN.value}":            BASE_ID + ItemIds.FRIEND_MARTIN,
    f"Store {ItemNames.KNIFE.value}":                    BASE_ID + ItemIds.KNIFE,
    f"Store {ItemNames.SUITCASE.value}":                 BASE_ID + ItemIds.SUITCASE,
    f"Store {ItemNames.PINT.value}":                     BASE_ID + ItemIds.PINT,
    f"Store {ItemNames.FLOWIAN.value}":                  BASE_ID + ItemIds.FLOWIAN,
    f"Store {ItemNames.BOMB.value}":                     BASE_ID + ItemIds.BOMB,
    f"Store {ItemNames.BELL.value}":                     BASE_ID + ItemIds.BELL,
    f"Store {ItemNames.DEMON_CORE.value}":               BASE_ID + ItemIds.DEMON_CORE,
    f"Store {ItemNames.APPLE.value}":                    BASE_ID + ItemIds.APPLE,
    f"Store {ItemNames.GAS_PUMPO.value}":                BASE_ID + ItemIds.GAS_PUMPO,
    f"Store {ItemNames.CD_PLAYER.value}":                BASE_ID + ItemIds.CD_PLAYER,
    f"Store {ItemNames.RADIO_BLIMBO.value}":             BASE_ID + ItemIds.RADIO_BLIMBO,
    f"Store {ItemNames.BINOCULBLO.value}":               BASE_ID + ItemIds.BINOCULBLO,
    f"Store {ItemNames.POLICE_CAR.value}":               BASE_ID + ItemIds.POLICE_CAR,
    f"Store {ItemNames.HAZELNUT.value}":                 BASE_ID + ItemIds.HAZELNUT,
    f"Store {ItemNames.ANTI_SADS.value}":                BASE_ID + ItemIds.ANTI_SADS,
    f"Store {ItemNames.TV_REMOTE.value}":                BASE_ID + ItemIds.TV_REMOTE,
    f"Store {ItemNames.PIANO.value}":                    BASE_ID + ItemIds.PIANO,
    f"Store {ItemNames.BRICK.value}":                    BASE_ID + ItemIds.BRICK,
    f"Store {ItemNames.LLOYD.value}":                    BASE_ID + ItemIds.LLOYD,
    f"Store {ItemNames.MANHOLE_COVER.value}":            BASE_ID + ItemIds.MANHOLE_COVER,
    f"Store {ItemNames.OLD_STATION_SIGN.value}":         BASE_ID + ItemIds.OLD_STATION_SIGN,
    f"Store {ItemNames.WARNING_SIGN.value}":             BASE_ID + ItemIds.WARNING_SIGN,
    f"Store {ItemNames.TRAIN_SIGN.value}":               BASE_ID + ItemIds.TRAIN_SIGN,
    f"Store {ItemNames.ORB.value}":                      BASE_ID + ItemIds.ORB,
    f"Store {ItemNames.MS_HEEL.value}":                  BASE_ID + ItemIds.MS_HEEL,
    f"Store {ItemNames.MR_HEEL.value}":                  BASE_ID + ItemIds.MR_HEEL,
    f"Store {ItemNames.WAFFLE.value}":                   BASE_ID + ItemIds.WAFFLE,
    f"Store {ItemNames.GREENIE.value}":                  BASE_ID + ItemIds.GREENIE,
    f"Store {ItemNames.PRIESTESS.value}":                BASE_ID + ItemIds.PRIESTESS,
    f"Store {ItemNames.BEENIE_SAVES_THE_KIDS.value}":    BASE_ID + ItemIds.BEENIE_SAVES_THE_KIDS,
    f"Store {ItemNames.HERMIT_CAN.value}":               BASE_ID + ItemIds.HERMIT_CAN,
    f"Store {ItemNames.BARREL.value}":                   BASE_ID + ItemIds.BARREL,
    f"Store {ItemNames.BOOKBLO.value}":                  BASE_ID + ItemIds.BOOKBLO,
    f"Store {ItemNames.FRIDGE.value}":                   BASE_ID + ItemIds.FRIDGE,
    f"Store {ItemNames.FRIDGLING.value}":                BASE_ID + ItemIds.FRIDGLING,
    f"Store {ItemNames.SNOWBALL.value}":                 BASE_ID + ItemIds.SNOWBALL,
    f"Store {ItemNames.LEECHES.value}":                  BASE_ID + ItemIds.LEECHES,
    f"Store {ItemNames.COOLING_ROD_PLIMBO.value}":       BASE_ID + ItemIds.COOLING_ROD_PLIMBO,
    f"Store {ItemNames.COOLING_ROD_FRIDGE_KING.value}":  BASE_ID + ItemIds.COOLING_ROD_FRIDGE_KING,
    f"Store {ItemNames.BEACH_BALL.value}":               BASE_ID + ItemIds.BEACH_BALL,
    f"Store {ItemNames.MILK_KLUBNIKA.value}":            BASE_ID + ItemIds.MILK_KLUBNIKA,
    f"Store {ItemNames.MIKK_MASSIVE.value}":             BASE_ID + ItemIds.MIKK_MASSIVE,
    f"Store {ItemNames.CHAIRAPIST.value}":               BASE_ID + ItemIds.CHAIRAPIST,
    f"Store {ItemNames.CAMERA.value}":                   BASE_ID + ItemIds.CAMERA,
    f"Store {ItemNames.YOLKY.value}":                    BASE_ID + ItemIds.YOLKY,
    f"Store {ItemNames.PAWN.value}":                     BASE_ID + ItemIds.PAWN,
    f"Store {ItemNames.ROOK.value}":                     BASE_ID + ItemIds.ROOK,
    f"Store {ItemNames.BISHOP.value}":                   BASE_ID + ItemIds.BISHOP,
    f"Store {ItemNames.QUEEN.value}":                    BASE_ID + ItemIds.QUEEN,
    f"Store {ItemNames.KING.value}":                     BASE_ID + ItemIds.KING,
    f"Store {ItemNames.FAKE_GYM.value}":                 BASE_ID + ItemIds.FAKE_GYM,
    f"Store {ItemNames.SPOONSWEET.value}":               BASE_ID + ItemIds.SPOONSWEET,
    f"Store {ItemNames.WRIKS_CELLAR.value}":             BASE_ID + ItemIds.WRIKS_CELLAR,
    f"Store {ItemNames.DOOR.value}":                     BASE_ID + ItemIds.DOOR,
    f"Store {ItemNames.FUNI_RACCOON_GAME_CD.value}":     BASE_ID + ItemIds.FUNI_RACCOON_GAME_CD,
    f"Store {ItemNames.GOLDEN_MONKEY.value}":            BASE_ID + ItemIds.GOLDEN_MONKEY,
    f"Store {ItemNames.GOO_MACHINE.value}":              BASE_ID + ItemIds.GOO_MACHINE,
    f"Store {ItemNames.BUTTERFLY.value}":                BASE_ID + ItemIds.BUTTERFLY,
    f"Store {ItemNames.PATRICK_O_BOBBLE.value}":         BASE_ID + ItemIds.PATRICK_O_BOBBLE,
    f"Store {ItemNames.DICEBLO.value}":                  BASE_ID + ItemIds.DICEBLO,
    f"Store {ItemNames.LUGHLING.value}":                 BASE_ID + ItemIds.LUGHLING,
    f"Store {ItemNames.BOOK_STACK.value}":               BASE_ID + ItemIds.BOOK_STACK,
    f"Store {ItemNames.TITO.value}":                     BASE_ID + ItemIds.TITO,
    f"Store {ItemNames.CHEESE_WOMAN.value}":             BASE_ID + ItemIds.CHEESE_WOMAN,
    f"Store {ItemNames.BRAZIL_KNIGHT.value}":            BASE_ID + ItemIds.BRAZIL_KNIGHT,
    f"Store {ItemNames.HINTBLO.value}":                  BASE_ID + ItemIds.HINTBLO,
    f"Store {ItemNames.REAL_FOOTBALL.value}":            BASE_ID + ItemIds.REAL_FOOTBALL,
    f"Store {ItemNames.DOGGY.value}":                    BASE_ID + ItemIds.DOGGY,
    f"Store {ItemNames.FUNI_RACCOON.value}":             BASE_ID + ItemIds.FUNI_RACCOON,
    f"Store {ItemNames.TONY_ENGINE.value}":              BASE_ID + ItemIds.TONY_ENGINE,
    f"Store {ItemNames.OUTDOOR_CHAIR.value}":            BASE_ID + ItemIds.OUTDOOR_CHAIR,
    f"Store {ItemNames.LIGHTNING_ROD.value}":            BASE_ID + ItemIds.LIGHTNING_ROD,
    f"Store {ItemNames.ROBIN.value}":                    BASE_ID + ItemIds.ROBIN,
    f"Store {ItemNames.GACHA_MACHINE.value}":            BASE_ID + ItemIds.GACHA_MACHINE,
    f"Store {ItemNames.BURGAR.value}":                   BASE_ID + ItemIds.BURGAR,
    
    "Get 1000 Score with a Vehicle":                     2001,
    "Get 2000 Score with a Vehicle":                     2002,
    "Get 3000 Score with a Vehicle":                     2003,
    "Get 4000 Score with a Vehicle":                     2004,
    "Get 5000 Score with a Vehicle":                     2005,
 
    "Eat Mystical Dumbbell - Act 1":                     3001,
    "Eat Mystical Dumbbell - Act 2":                     3002,
    "Eat Mystical Dumbbell - Act 3":                     3003,
    "Eat Mystical Dumbbell - Act 4":                     3004,
 
    "Purchase Car Radio Upgrade":                        4001,
    "Purchase Car Toaster Upgrade":                      4002,
    "Purchase Car Boost Upgrade":                        4003,
 
    "Find Sun Hat":                                      6001,
    "Find Sombrero":                                     6002,
    "Find Top Hat":                                      6003,
    "Find Jester Hat":                                   6004,
    "Find Raccoon Hat":                                  6005,
    "Find Media Player Hat":                             6006,
    "Find Fridge Crown":                                 6007,
    "Find Patty Hat":                                    6008,
 
    "Eat Green Mystical Jewel":                          7001,
    "Eat Blue Mystical Jewel":                           7002,
    "Eat Purple Mystical Jewel":                         7003,
    "Eat Red Mystical Jewel":                            7004,
 
    # --- Euro collectibles --- 
    "Norwich: Euro at train station":                    8001,
    "Norwich: Euro at chicken farm island":              8002,
    "Chicken Farm: Euro on pillar":                      8003,
    "Gym: Euro on roof with vending machine":            8004,
    "Gym: Euro behind building":                         8005,
    "Gym: Euro at end of train tracks":                  8006,
    "Gym: Euro on bee sign under clouds":                8007,
    "Tyre: Euro on roof of entrance":                    8008,
    "Water Zone: Euro under stairs underwater":          8009,
    "Beenie Death: Euro behind cross":                   8010,
    "Canyon: Euro on edge of canyon":                    8011,
    "Trasco: Euro on edge wall 1":                       8012,
    "Trasco: Euro on edge wall 2":                       8013,
    "Trasco: Euro on edge wall 3":                       8014,
    "City: Euro on watertower":                          8015,
    "City: Euro near boat on edge of city":              8016,
    "City: Euro at Robin P. Bobin Store":                8017,
    "City: Euro next to Robin P. Bobin Store":           8018,
    "City: Euro near Guns stands":                       8019,
    "City: Euro under city on girders 1":                8020,
    "City: Euro under city on girders 2":                8021,
    "City: Euro under city on girders 3":                8022,
    "City: Euro under city on girders 4":                8023,
    "City: Euro near cheese wheel":                      8024,
    "Village: Euro on castle":                           8025,
    "Wastes: Euro on top of breakfast building":         8027,
    "Wastes: Euro on top of chinese building":           8028,
    "Wastes: Euro on lower end of chinese building":     8029,
    "Wastes: Euro on sad therapy sign building":         8030,
    "Wastes: Euro nearby mystical dumbbell in flowers":  8031,
    "Wastes: Euro on road edge":                         8032,
    "Wastes: Euro on dead blimbos building":             8033,
    "Desert: Euro on tilted building":                   8034,
    "Desert: Euro in moai head pool 1":                  8035,
    "Desert: Euro in moai head pool 2":                  8036,
    "Desert: Euro in moai head pool 3":                  8037,
    "Desert: Euro in moai head pool 4":                  8038,
    "Desert: Euro in moai head pool 5":                  8039,
    "Desert: Euro in moai head pool 6":                  8040,
    "Desert: Euro on pillar near MFC":                   8041,
    "Desert: Euro on yellow house roof in fridge land":  8042,
    "Desert: Euro in New Buisness HQ":                   8043,
    "Desert: Euro on top of fridge land skull":          8044,
    "Desert: Euro on blue house roof in fridge land":    8045,
    "Desert: Euro in BLMB nuclear reactor":              8046,
    "Brazil: Euro on middle hill":                       8047,
    "Hat Store: Euro reward after saving Toastie":       8048,
    "Bildal Mines: Euro gold bar from pickaxe mining":   8049,
    "Gym: Euro reward after Moai picture":               8050,
 
    # --- Random Extras --- 
    "Complete Behrman Speedway in under 1 minute":       9001,
    "Unlock Tony/Fork Vehicle":                          9002,
    "Unlock Horse Vehicle":                              9003,
}

# All non-store regions and their locations
REGION_LOCATIONS: dict[str, list[str]] = {
    ## Things that are in multiple places just go into Dumpster region
    "Dumpster": [
        "Purchase Car Radio Upgrade",
        "Purchase Car Toaster Upgrade",
        "Purchase Car Boost Upgrade",
        "Get 1000 Score with a Vehicle",
        "Get 2000 Score with a Vehicle",
        "Get 3000 Score with a Vehicle",
        "Get 4000 Score with a Vehicle",
        "Get 5000 Score with a Vehicle",
    ],
    
    ## Norwich Cluster
    "Norwich": [
        "Find Sun Hat",
        "Norwich: Euro at train station",
        "Norwich: Euro at chicken farm island",
    ],
    "HAT STORE": [
        "Hat Store: Euro reward after saving Toastie",
    ],
    "Chicken Farm": [
        "Find Sombrero",
        "Chicken Farm: Euro on pillar",
    ],
    "Behrman Speedway": [
        "Complete Behrman Speedway in under 1 minute",
    ],
    "da Water Zone": [
        "Eat Green Mystical Jewel",
        "Water Zone: Euro under stairs underwater",
    ],

    ## Gym Cluster
    "Behrman Gymnasium": [
        "Eat Mystical Dumbbell - Act 1",
        "Gym: Euro on roof with vending machine",
        "Gym: Euro behind building",
        "Gym: Euro at end of train tracks",
        "Gym: Euro on bee sign under clouds",
        "Gym: Euro reward after Moai picture",
    ],
    "Tyre World": [
        "Tyre: Euro on roof of entrance",
    ],

    ## Museum Cluster
    "Museum": [
        "Find Top Hat",
    ],
    "Chamber": [
        "Eat Mystical Dumbbell - Act 2",
    ],

    ## RCS Cluster
    "The Pão de Açucar (Brazil)": [
        "Brazil: Euro on middle hill",
    ],

    ## Beenie HQ Cluster
    "Howth": [
        "Eat Blue Mystical Jewel",
    ],

    ## Factory Cluster
    "The Process": [
        "Find Jester Hat",
    ],
    "Beenies Ascension": [
        "Beenie Death: Euro behind cross",
    ],

    ## Village Cluster
    "Blimbo Village": [
        "Find Media Player Hat",
        "Village: Euro on castle",
    ],
    "Petrol Station": [
        "Unlock Horse Vehicle",
    ],
    "the forest": [
        "Find Raccoon Hat",
    ],
    "Bildal Mines": [
        "Bildal Mines: Euro gold bar from pickaxe mining",
    ],
    "Mikk Barge": [
        "Eat Purple Mystical Jewel",
    ],

    ## Trasco Cluster
    "Trasco Carpark": [
        "Eat Mystical Dumbbell - Act 3",
        "Trasco: Euro on edge wall 1",
        "Trasco: Euro on edge wall 2",
        "Trasco: Euro on edge wall 3",
    ],

    ## City Cluster
    "Blimbo City": [
        "City: Euro on watertower",
        "City: Euro near boat on edge of city",
        "City: Euro at Robin P. Bobin Store",
        "City: Euro next to Robin P. Bobin Store",
        "City: Euro near Guns stands",
        "City: Euro under city on girders 1",
        "City: Euro under city on girders 2",
        "City: Euro under city on girders 3",
        "City: Euro under city on girders 4",
        "City: Euro near cheese wheel",
    ],
    "Pub": [
        "Find Patty Hat",
    ],
    "The Forklift Problem": [
        "Unlock Tony/Fork Vehicle",
    ],

    ## Canyon Cluster
    "Canyon": [
        "Canyon: Euro on edge of canyon",
    ],

    ## Wastes Cluster
    "Municipal Wastes": [
        "Eat Mystical Dumbbell - Act 4",
        "Wastes: Euro on top of breakfast building",
        "Wastes: Euro on top of chinese building",
        "Wastes: Euro on lower end of chinese building",
        "Wastes: Euro on sad therapy sign building",
        "Wastes: Euro nearby mystical dumbbell in flowers",
        "Wastes: Euro on road edge",
        "Wastes: Euro on dead blimbos building",
    ],

    ## Desert Cluster
    "The Desert": [
        "Find Fridge Crown",
        "Desert: Euro on tilted building",
        "Desert: Euro in moai head pool 1",
        "Desert: Euro in moai head pool 2",
        "Desert: Euro in moai head pool 3",
        "Desert: Euro in moai head pool 4",
        "Desert: Euro in moai head pool 5",
        "Desert: Euro in moai head pool 6",
        "Desert: Euro on pillar near MFC",
        "Desert: Euro on yellow house roof in fridge land",
        "Desert: Euro in New Buisness HQ",
        "Desert: Euro on top of fridge land skull",
        "Desert: Euro on blue house roof in fridge land",
        "Desert: Euro in BLMB nuclear reactor",
    ],
    "da Dry Zone": [
        "Eat Red Mystical Jewel",
    ],
}


class FuniRaccoonLocation(Location):
    game = "Funi Raccoon Game"


def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


_EURO_LOCATIONS  = {n for n, i in LOCATION_NAME_TO_ID.items() if 8001 <= i <= 8999}
_GEM_LOCATIONS   = {n for n, i in LOCATION_NAME_TO_ID.items() if 7001 <= i <= 7999}
_HAT_LOCATIONS   = {n for n, i in LOCATION_NAME_TO_ID.items() if 6001 <= i <= 6999}


def get_excluded_locations(world: FuniRaccoonWorld) -> set[str]:
    excluded: set[str] = set()
    if not world.options.eurosanity:
        excluded |= _EURO_LOCATIONS
    if not world.options.gemsanity:
        excluded |= _GEM_LOCATIONS
    if not world.options.hatsanity:
        excluded |= _HAT_LOCATIONS
    return excluded


def create_all_locations(world: FuniRaccoonWorld) -> None:
    create_store_locations(world)
    create_regular_locations(world)
    create_events(world)


def create_store_locations(world: FuniRaccoonWorld) -> None:
    for item in ItemNames:
        region = world.get_region(item.value)
        region.add_locations(get_location_names_with_ids([f"Store {item.value}"]), FuniRaccoonLocation)


def create_regular_locations(world: FuniRaccoonWorld) -> None:
    excluded = get_excluded_locations(world)
    for region_name, location_names in REGION_LOCATIONS.items():
        enabled = [name for name in location_names if name not in excluded]
        region = world.get_region(region_name)
        region.add_locations(get_location_names_with_ids(enabled), FuniRaccoonLocation)


def create_events(world: FuniRaccoonWorld) -> None:
    gully_region = world.get_region("The Gully")
    gully_region.add_event(
        "Victory", "Victory", location_type=FuniRaccoonLocation, item_type=items.FuniRaccoonItem
    )
