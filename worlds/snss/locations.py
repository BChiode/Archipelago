from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import SNSSWorld

from .constants import SNSSLocationData, SNSSRegionData

# Every location must have a unique integer ID associated with it.
# We will have a lookup from location name to ID here that, in world.py, we will import and bind to the world class.
# Even if a location doesn't exist on specific options, it must be present in this lookup.
LOCATION_NAME_TO_ID = {
    SNSSLocationData.LAB_B1F_LEFT_CHEST: 1,
    SNSSLocationData.LAB_B1F_RIGHT_CHEST: 2,
    SNSSLocationData.LAB_B2F_CHEST: 3,
    SNSSLocationData.LAB_B2F_LEFT_ROOM_CHEST: 4,
    SNSSLocationData.LAB_B4F_CHEST: 5,
    SNSSLocationData.LAB_B6F_ROOM_LEFT_CHEST: 6,
    SNSSLocationData.LAB_B6F_ROOM_RIGHT_CHEST: 7,
    SNSSLocationData.LAB_B7F_HIDDEN_ROOM_CHEST: 8,
    SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_LEFT_CHEST: 9,
    SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_LEFT_MIDDLE_CHEST: 10,
    SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_MIDDLE_CHEST: 11,
    SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_RIGHT_MIDDLE_CHEST: 12,
    SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_RIGHT_CHEST: 13,
    SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_LEFT_CHEST: 14,
    SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_LEFT_MIDDLE_CHEST: 15,
    SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_MIDDLE_CHEST: 16,
    SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_RIGHT_MIDDLE_CHEST: 17,
    SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_RIGHT_CHEST: 18,
    SNSSLocationData.LAB_B9F_ROOM_CHEST: 19,
    SNSSLocationData.LAB_B13F_ROOM_CHEST: 20,
    SNSSLocationData.LAB_B14F_ROOM_TOP_CHEST: 21,
    SNSSLocationData.LAB_B14F_ROOM_RIGHT_CHEST: 22,
    SNSSLocationData.LAB_B15F_ROOM_CHEST: 23,
    SNSSLocationData.LAB_B16F_HIDDEN_ROOM_LEFT_CHEST: 24,
    SNSSLocationData.LAB_B16F_HIDDEN_ROOM_RIGHT_CHEST: 25,
    SNSSLocationData.LAB_B18F_TOP_RIGHT_ROOM_LEFT_CHEST: 26,
    SNSSLocationData.LAB_B18F_TOP_RIGHT_ROOM_MIDDLE_CHEST: 27,
    SNSSLocationData.LAB_B18F_TOP_RIGHT_ROOM_RIGHT_CHEST: 28,
    SNSSLocationData.LAB_B18F_TOP_LEFT_ROOM_LEFT_CHEST: 29,
    SNSSLocationData.LAB_B18F_TOP_LEFT_ROOM_MIDDLE_CHEST: 30,
    SNSSLocationData.LAB_B18F_TOP_LEFT_ROOM_RIGHT_CHEST: 31,
    # Location IDs don't need to be sequential, as long as they're unique and greater than 0.
    SNSSLocationData.LAB_B18F_REPEATING_STAIRS_CHEST: 50, #32

}


# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class SNSSLocation(Location):
    game: str = "Summon Night Swordcraft Story"


# Let's make one more helper method before we begin actually creating locations.
# Later on in the code, we'll want specific subsections of LOCATION_NAME_TO_ID.
# To reduce the chance of copy-paste errors writing something like {"Chest": LOCATION_NAME_TO_ID["Chest"]},
# let's make a helper method that takes a list of location names and returns them as a dict with their IDs.
# Note: There is a minor typing quirk here. Some functions want location addresses to be an "int | None",
# so while our function here only ever returns dict[str, int], we annotate it as dict[str, int | None].
def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: SNSSWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: SNSSWorld) -> None:
    # Finally, we need to put the Locations ("checks") into their regions.
    # Once again, before we do anything, we can grab our regions we created by using world.get_region()
    
    #No checks here yet
    menu = world.get_region("Menu")
    low_wystern = world.get_region(SNSSRegionData.LOW_WYSTERN)
    central_tower = world.get_region(SNSSRegionData.CENTRAL_TOWER)
    
    lab_1 = world.get_region(SNSSRegionData.LABYRINTH_1)
    lab_2 = world.get_region(SNSSRegionData.LABYRINTH_2)
    lab_3 = world.get_region(SNSSRegionData.LABYRINTH_3)
   

    # One way to create locations is by just creating them directly via their constructor.
    lab3_chest = SNSSLocation(
        world.player, SNSSLocationData.LAB_B18F_REPEATING_STAIRS_CHEST, 
        world.location_name_to_id[SNSSLocationData.LAB_B18F_REPEATING_STAIRS_CHEST], 
        lab_3
    )

    # You can then add them to the region.
    lab_3.locations.append(lab3_chest)

    
    # A simpler way to do this is by using the region.add_locations helper.
    # For this, you need to have a dict of location names to their IDs (i.e. a subset of location_name_to_id)
    # Aha! So that's why we made that "get_location_names_with_ids" helper method earlier.
    # You also need to pass your overridden Location class.
    lab_2_chests = get_location_names_with_ids(
        [
        SNSSLocationData.LAB_B13F_ROOM_CHEST, 
        SNSSLocationData.LAB_B14F_ROOM_TOP_CHEST,
        SNSSLocationData.LAB_B14F_ROOM_RIGHT_CHEST,
        SNSSLocationData.LAB_B15F_ROOM_CHEST,
        SNSSLocationData.LAB_B16F_HIDDEN_ROOM_LEFT_CHEST,
        SNSSLocationData.LAB_B16F_HIDDEN_ROOM_RIGHT_CHEST,
        SNSSLocationData.LAB_B18F_TOP_RIGHT_ROOM_LEFT_CHEST,
        SNSSLocationData.LAB_B18F_TOP_RIGHT_ROOM_MIDDLE_CHEST,
        SNSSLocationData.LAB_B18F_TOP_RIGHT_ROOM_RIGHT_CHEST,
        SNSSLocationData.LAB_B18F_TOP_LEFT_ROOM_LEFT_CHEST,
        SNSSLocationData.LAB_B18F_TOP_LEFT_ROOM_MIDDLE_CHEST,
        SNSSLocationData.LAB_B18F_TOP_LEFT_ROOM_RIGHT_CHEST
        ]
    )
    lab_2.add_locations(lab_2_chests, SNSSLocation)

    lab_1_chests = get_location_names_with_ids(
        [
        SNSSLocationData.LAB_B1F_LEFT_CHEST,
        SNSSLocationData.LAB_B1F_RIGHT_CHEST,
        SNSSLocationData.LAB_B2F_CHEST,
        SNSSLocationData.LAB_B2F_LEFT_ROOM_CHEST,
        SNSSLocationData.LAB_B4F_CHEST,
        SNSSLocationData.LAB_B6F_ROOM_LEFT_CHEST,
        SNSSLocationData.LAB_B6F_ROOM_RIGHT_CHEST,
        SNSSLocationData.LAB_B7F_HIDDEN_ROOM_CHEST,
        SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_LEFT_CHEST,
        SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_LEFT_MIDDLE_CHEST,
        SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_MIDDLE_CHEST,
        SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_RIGHT_MIDDLE_CHEST,
        SNSSLocationData.LAB_B8F_LEFT_HIDDEN_ROOM_RIGHT_CHEST,
        SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_LEFT_CHEST,
        SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_LEFT_MIDDLE_CHEST,
        SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_MIDDLE_CHEST,
        SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_RIGHT_MIDDLE_CHEST,
        SNSSLocationData.LAB_B8F_RIGHT_HIDDEN_ROOM_RIGHT_CHEST,
        SNSSLocationData.LAB_B9F_ROOM_CHEST
        ]
    )
    lab_1.add_locations(lab_1_chests, SNSSLocation)

    #top_left_room_locations = get_location_names_with_ids(["Top Left Room Chest"])
    #top_left_room.add_locations(top_left_room_locations, APQuestLocation)

    #right_room_locations = get_location_names_with_ids(["Right Room Enemy Drop"])
    #right_room.add_locations(right_room_locations, APQuestLocation)

    # Locations may be in different regions depending on the player's options.
    # In our case, the hammer option puts the Top Middle Chest into its own room called Top Middle Room.
    ''' Removing since no locations specific scenario yet, deep labyrinth would be here
    top_middle_room_locations = get_location_names_with_ids(["Top Middle Chest"])
    if world.options.hammer:
        top_middle_room = world.get_region("Top Middle Room")
        top_middle_room.add_locations(top_middle_room_locations, APQuestLocation)
    else:
        overworld.add_locations(top_middle_room_locations, APQuestLocation)

    # Locations may exist only if the player enables certain options.
    # In our case, the extra_starting_chest option adds the Bottom Left Extra Chest location.
    if world.options.extra_starting_chest:
        # Once again, it is important to stress that even though the Bottom Left Extra Chest location doesn't always
        # exist, it must still always be present in the world's location_name_to_id.
        # Whether the location actually exists in the seed is purely determined by whether we create and add it here.
        bottom_left_extra_chest = get_location_names_with_ids(["Bottom Left Extra Chest"])
        overworld.add_locations(bottom_left_extra_chest, APQuestLocation)
    '''


def create_events(world: SNSSWorld) -> None:
    '''
    Not many events in first test, just opening the final chest on B18F

    # Sometimes, the player may perform in-game actions that allow them to progress which are not related to Items.
    # In our case, the player must press a button in the top left room to open the final boss door.
    # AP has something for this purpose: "Event locations" and "Event items".
    # An event location is no different than a regular location, except it has the address "None".
    # It is treated during generation like any other location, but then it is discarded.
    # This location cannot be "sent" and its item cannot be "received", but the item can be used in logic rules.
    # Since we are creating more locations and adding them to regions, we need to grab those regions again first.
    top_left_room = world.get_region("Top Left Room")
    final_boss_room = world.get_region("Final Boss Room")

    # One way to create an event is simply to use one of the normal methods of creating a location.
    button_in_top_left_room = SNSSLocation(world.player, "Top Left Room Button", None, top_left_room)
    top_left_room.locations.append(button_in_top_left_room)

    # We then need to put an event item onto the location.
    # An event item is an item whose code is "None" (same as the event location's address),
    # and whose classification is "progression". Item creation will be discussed more in items.py.
    # Note: Usually, items are created in world.create_items(), which for us happens in items.py.
    # However, when the location of an item is known ahead of time (as is the case with an event location/item pair),
    # it is common practice to create the item when creating the location.
    # Since locations also have to be finalized after world.create_regions(), which runs before world.create_items(),
    # we'll create both the event location and the event item in our locations.py code.
    button_item = items.APQuestItem("Top Left Room Button Pressed", ItemClassification.progression, None, world.player)
    button_in_top_left_room.place_locked_item(button_item)

    # A way simpler way to do create an event location/item pair is by using the region.create_event helper.
    # Luckily, we have another event we want to create: The Victory event.
    # We will use this event to track whether the player can win the game.
    # The Victory event is a completely optional abstraction - This will be discussed more in set_rules().
    final_boss_room.add_event(
        "Final Boss Defeated", "Victory", location_type=SNSSLocation, item_type=items.SNSSItem
    )

    # If you create all your regions and locations line-by-line like this,
    # the length of your create_regions might get out of hand.
    # Many worlds use more data-driven approaches using dataclasses or NamedTuples.
    # However, it is worth understanding how the actual creation of regions and locations works,
    # That way, we're not just mindlessly copy-pasting! :)
    '''

    final_floor = world.get_region(SNSSRegionData.LABYRINTH_3)
    final_floor.add_event(
            "Final Chest Opened", "Victory", location_type=SNSSLocation, item_type=items.SNSSItem
        )