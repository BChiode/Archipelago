from __future__ import annotations
from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import SNSSWorld

from .constants import SNSSItemData

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.
ITEM_NAME_TO_ID = {
    # Keys (Lab 1 is starting inv)
    SNSSItemData.LAB_KEY_1: 1,
    SNSSItemData.LAB_KEY_2: 2,
    SNSSItemData.LAB_KEY_3: 3,

    # Ship Key for testing two classifications
    SNSSItemData.SHIP_KEY: 4,

    # Progression Techniques (Progressive or not)
    SNSSItemData.TECH_SWD_NOVICE_KNIFE: 5,
    SNSSItemData.TECH_SWD_IRON_SABER: 6,
    SNSSItemData.TECH_SWD_SHARP_DAGGER: 7,
    SNSSItemData.TECH_SWD_GLADIUS: 8,
    SNSSItemData.TECH_SWD_ZANTETSU_BLADE: 9,

    # Useful equips
    SNSSItemData.CRAFTLORD_RING: 10,
    SNSSItemData.CRAFTLORD_BRACER: 11,
    SNSSItemData.CRAFTLORD_BOOTS: 12,
    SNSSItemData.CRAFTLORD_AMULET: 13,

    # Consumables & Materials (filler)
    SNSSItemData.BANDAGE: 14,
    SNSSItemData.KICKER_POTION: 15,
    SNSSItemData.KLOTZEN_POTION: 16,
    SNSSItemData.IRON_ORE: 17,
    SNSSItemData.MARTIAL_ORE: 18,
    SNSSItemData.LARGE_FISHHOOK: 19,
    SNSSItemData.BEAST_FOSSILS: 20,

    # Small Key if Deep Labyrinth is active for testing
    SNSSItemData.SMALL_KEY: 21,

}

# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {

    # Keys (Lab 1 is starting inv)
    SNSSItemData.LAB_KEY_1: ItemClassification.progression,
    SNSSItemData.LAB_KEY_2: ItemClassification.progression,
    SNSSItemData.LAB_KEY_3: ItemClassification.progression,

    # Ship Key for testing two classifications
    SNSSItemData.SHIP_KEY: ItemClassification.progression | ItemClassification.useful,


    # Progression Techniques (Progressive or not)
    SNSSItemData.TECH_SWD_NOVICE_KNIFE: ItemClassification.progression,
    SNSSItemData.TECH_SWD_IRON_SABER: ItemClassification.progression,
    SNSSItemData.TECH_SWD_SHARP_DAGGER: ItemClassification.progression,
    SNSSItemData.TECH_SWD_GLADIUS: ItemClassification.progression,
    SNSSItemData.TECH_SWD_ZANTETSU_BLADE: ItemClassification.progression,

    # Useful equips
    SNSSItemData.CRAFTLORD_RING: ItemClassification.useful,
    SNSSItemData.CRAFTLORD_BRACER: ItemClassification.useful,
    SNSSItemData.CRAFTLORD_BOOTS: ItemClassification.useful,
    SNSSItemData.CRAFTLORD_AMULET: ItemClassification.useful,

    # Consumables & Materials (filler)
    SNSSItemData.BANDAGE: ItemClassification.filler,
    SNSSItemData.KICKER_POTION: ItemClassification.filler,
    SNSSItemData.KLOTZEN_POTION: ItemClassification.filler,
    SNSSItemData.IRON_ORE: ItemClassification.filler,
    SNSSItemData.MARTIAL_ORE: ItemClassification.filler,
    SNSSItemData.LARGE_FISHHOOK: ItemClassification.filler,
    SNSSItemData.BEAST_FOSSILS: ItemClassification.filler,

    # Small Key if Deep Labyrinth is active for testing
    SNSSItemData.SMALL_KEY: ItemClassification.progression,
}


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class SNSSItem(Item):
    game: str = "Summon Night Swordcraft Story"

# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.

def get_random_filler_item_name(world: SNSSWorld) -> str:
    # APQuest has an option called "trap_chance".
    # This is the percentage chance that each filler item is a Math Trap instead of a Confetti Cannon.
    # For this purpose, we need to use a random generator.

    # IMPORTANT: Whenever you need to use a random generator, you must use world.random.
    # This ensures that generating with the same generator seed twice yields the same output.
    # DO NOT use a bare random object from Python's built-in random module.
    '''
    No traps yet
    if world.random.randint(0, 99) < world.options.trap_chance:
        return "Math Trap"
    return "Confetti Cannon"
    '''
    return world.random.choice(
        [
        SNSSItemData.BANDAGE,
        SNSSItemData.KICKER_POTION,
        SNSSItemData.KLOTZEN_POTION, 
        SNSSItemData.IRON_ORE, 
        SNSSItemData.MARTIAL_ORE,
        SNSSItemData.LARGE_FISHHOOK,
        SNSSItemData.BEAST_FOSSILS
        ])

   


def create_item_with_correct_classification(world: SNSSWorld, name: str) -> SNSSItem:
    # Our world class must have a create_item() function that can create any of our items by name at any time.
    # So, we make this helper function that creates the item by name with the correct classification.
    # Note: This function's content could just be the contents of world.create_item in world.py directly,
    # but it seemed nicer to have it in its own function over here in items.py.
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    # It is perfectly normal and valid for an item's classification to differ based on the player's options.
    # In our case, Health Upgrades are only relevant to logic (and thus labeled as "progression") in hard mode.
    #if name == "Health Upgrade" and world.options.hard_mode:
    #    classification = ItemClassification.progression

    return SNSSItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


# With those two helper functions defined, let's now get to actually creating and submitting our itempool.
def create_all_items(world: SNSSWorld) -> None:
    # This is the function in which we will create all the items that this world submits to the multiworld item pool.
    # There must be exactly as many items as there are locations.
    # In our case, there are either six or seven locations.
    # We must make sure that when there are six locations, there are six items,
    # and when there are seven locations, there are seven items.

    # Creating items should generally be done via the world's create_item method.
    # First, we create a list containing all the items that always exist.

    itempool: list[Item] = [
        # Testing Lab Key 1 in starting inventory
        #world.create_item(SNSSItemData.LAB_KEY_1),
        world.create_item(SNSSItemData.LAB_KEY_2),
        world.create_item(SNSSItemData.LAB_KEY_3),

        world.create_item(SNSSItemData.SHIP_KEY),

        world.create_item(SNSSItemData.TECH_SWD_NOVICE_KNIFE),
        world.create_item(SNSSItemData.TECH_SWD_IRON_SABER),
        world.create_item(SNSSItemData.TECH_SWD_SHARP_DAGGER),
        world.create_item(SNSSItemData.TECH_SWD_GLADIUS),
        world.create_item(SNSSItemData.TECH_SWD_ZANTETSU_BLADE),

        world.create_item(SNSSItemData.CRAFTLORD_RING),
        world.create_item(SNSSItemData.CRAFTLORD_BRACER),
        world.create_item(SNSSItemData.CRAFTLORD_BOOTS),
        world.create_item(SNSSItemData.CRAFTLORD_AMULET),
    ]

    # Some items may only exist if the player enables certain options.
    # In our case, If the hammer option is enabled, the sixth item is the Hammer.
    # Otherwise, we add a filler Confetti Cannon.
    
    # Small Key for Deep Labyrinth, just for testing
    if world.options.deep_labyrinth_access:
        # Once again, it is important to stress that even though the Hammer doesn't always exist,
        # it must be present in the worlds item_name_to_id.
        # Whether it is actually in the itempool is determined purely by whether we create and add the item here.
        itempool.append(world.create_item(SNSSItemData.SMALL_KEY))

    # Archipelago requires that each world submits as many locations as it submits items.
    # This is where we can use our filler and trap items.
    # APQuest has two of these: The Confetti Cannon and the Math Trap.
    # (Unfortunately, Archipelago is a bit ambiguous about its terminology here:
    #  "filler" is an ItemClassification separate from "trap", but in a lot of its functions,
    #  Archipelago will use "filler" to just mean "an additional item created to fill out the itempool".
    #  "Filler" in this sense can technically have any ItemClassification,
    #  but most commonly ItemClassification.filler or ItemClassification.trap.
    #  Starting here, the word "filler" will be used to collectively refer to APQuest's Confetti Cannon and Math Trap,
    #  which are ItemClassification.filler and ItemClassification.trap respectively.)
    # Creating filler items works the same as any other item. But there is a question:
    # How many filler items do we actually need to create?
    # In regions.py, we created either six or seven locations depending on the "extra_starting_chest" option.
    # In this function, we have created five or six items depending on whether the "hammer" option is enabled.
    # We *could* have a really complicated if-else tree checking the options again, but there is a better way.
    # We can compare the size of our itempool so far to the number of locations in our world.

    # The length of our itempool is easy to determine, since we have it as a list.
    number_of_items = len(itempool)

    # The number of locations is also easy to determine, but we have to be careful.
    # Just calling len(world.get_locations()) would report an incorrect number, because of our *event locations*.
    # What we actually want is the number of *unfilled* locations. Luckily, there is a helper method for this:
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    # Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    # Finally, we create that many filler items and add them to the itempool.
    # To create our filler, we could just use world.create_item("Confetti Cannon").
    # But there is an alternative that works even better for most worlds, including APQuest.
    # As discussed above, our world must have a get_filler_item_name() function defined,
    # which must return the name of an infinitely repeatable filler item.
    # Defining this function enables the use of a helper function called world.create_filler().
    # You can just use this function directly to create as many filler items as you need to complete your itempool.
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    # But... is that the right option for your game? Let's explore that.
    # For some games, the concepts of "regular itempool filler" and "additionally created filler" are different.
    # These games might want / require specific amounts of specific filler items in their regular pool.
    # To achieve this, they will have to intentionally create the correct quantities using world.create_item().
    # They may still use world.create_filler() to fill up the rest of their itempool with "repeatable filler",
    # after creating their "specific quantity" filler and still having room left over.

    # But there are many other games which *only* have infinitely repeatable filler items.
    # They don't care about specific amounts of specific filler items, instead only caring about the proportions.
    # In this case, world.create_filler() can just be used for the entire filler itempool.
    # APQuest is one of these games:
    # Regardless of whether it's filler for the regular itempool or additional filler for item links / etc.,
    # we always just want a Confetti Cannon or a Math Trap depending on the "trap_chance" option.
    # We defined this behavior in our get_random_filler_item_name() function, which in world.py,
    # we'll bind to world.get_filler_item_name(). So, we can just use world.create_filler() for all of our filler.

    # Anyway. With our world's itempool finalized, we now need to submit it to the multiworld itempool.
    # This is how the generator actually knows about the existence of our items.
    world.multiworld.itempool += itempool

    # Sometimes, you might want the player to start with certain items already in their inventory.
    # These items are called "precollected items".
    # They will be sent as soon as they connect for the first time (depending on your client's item handling flag).
    # Players can add precollected items themselves via the generic "start_inventory" option.
    # If you want to add your own precollected items, you can do so via world.push_precollected().
    #if world.options.start_with_one_confetti_cannon:
        # We're adding a filler item, but you can also add progression items to the player's precollected inventory.
        #starting_confetti_cannon = world.create_item("Confetti Cannon")
        #world.push_precollected(starting_confetti_cannon)

    # Forcing Lab Key 1 directly
    starting_lab_key1 = world.create_item(SNSSItemData.LAB_KEY_1)
    world.push_precollected(starting_lab_key1)
