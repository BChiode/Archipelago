from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .world import SNSSWorld


from BaseClasses import Entrance, Region
from .constants import SNSSRegionData, SNSSItemData, SNSSEntranceData


# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).

def create_and_connect_regions(world: SNSSWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: SNSSWorld) -> None:
    # Shorten the variable name

    # Creating a region is as simple as calling the constructor of the Region class.
    menu = Region("Menu", world.player, world.multiworld)
    low_wystern = Region(SNSSRegionData.LOW_WYSTERN, world.player, world.multiworld)
    central_tower = Region(SNSSRegionData.CENTRAL_TOWER, world.player, world.multiworld)
    lab_1 = Region(SNSSRegionData.LABYRINTH_1, world.player, world.multiworld)
    lab_2 = Region(SNSSRegionData.LABYRINTH_2, world.player, world.multiworld)
    lab_3 = Region(SNSSRegionData.LABYRINTH_3, world.player, world.multiworld)
    
    
    # Let's put all these regions in a list.
    regions = [menu, low_wystern, central_tower, lab_1, lab_2, lab_3]

    # Some regions may only exist if the player enables certain options.
    # Deep Labyrinth Option.
    if world.options.deep_labyrinth_access:
        deep_lab = Region(SNSSRegionData.DEEP_LABYRINTH, world.player, world.multiworld)
        regions.append(deep_lab)

    # We now need to add these regions to multiworld.regions so that AP knows about their existence.
    world.multiworld.regions += regions


def connect_regions(world: SNSSWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).

    menu = world.get_region("Menu")
    wystern = world.get_region(SNSSRegionData.LOW_WYSTERN)
    central_tower = world.get_region(SNSSRegionData.CENTRAL_TOWER)
    lab_1 = world.get_region(SNSSRegionData.LABYRINTH_1)
    lab_2 = world.get_region(SNSSRegionData.LABYRINTH_2)
    lab_3 = world.get_region(SNSSRegionData.LABYRINTH_3)

    # Okay, now we can get connecting. For this, we need to create Entrances.
    # Entrances are inherently one-way, but crucially, AP assumes you can always return to the origin region.
    # One way to create an Entrance is by calling the Entrance constructor.
    menu_to_wystern = Entrance(world.player, SNSSEntranceData.MENU_TO_WYSTERN, parent=menu)
    menu.exits.append(menu_to_wystern)

    # You can then connect the Entrance to the target region.
    menu_to_wystern.connect(wystern)

    # An even easier way is to use the region.connect helper.
    wystern.connect(central_tower, SNSSEntranceData.WYSTERN_TO_CENTRAL)
    central_tower.connect(lab_1, SNSSEntranceData.CENTRAL_TO_LAB_1)

    # The region.connect helper even allows adding a rule immediately.
    # We'll talk more about rule creation in the set_all_rules() function in rules.py.
    lab_1.connect(lab_2, SNSSEntranceData.LAB_1_TO_LAB_2, 
                  lambda state: state.has(SNSSItemData.LAB_KEY_2, world.player))
    lab_1.connect(lab_3, SNSSEntranceData.LAB_1_TO_LAB_3, 
                      lambda state: state.has(SNSSItemData.LAB_KEY_3, world.player))

    # Some Entrances may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # In this case, we previously created an extra "Top Middle Room" region that we now need to connect to Overworld.
    # Test only, needs to be B50F for real locations
    if world.options.deep_labyrinth_access:
        deep_lab = world.get_region(SNSSRegionData.DEEP_LABYRINTH)
        lab_3.connect(deep_lab, SNSSEntranceData.B50F_TO_DEEP_LAB)
