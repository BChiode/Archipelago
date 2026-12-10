from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .options import DeepLabyrinthAccess

if TYPE_CHECKING:
    from .world import SNSSWorld

from .constants import SNSSEntranceData, SNSSItemData, SNSSLocationData

#HAS_KEY = Has("Key") 
 # Hmm, what could this be? A little foreshadowing perhaps? :) You'll find out if you keep reading!

HAS_LAB_KEY_2 = Has(SNSSItemData.LAB_KEY_2)
HAS_LAB_KEY_3 = Has(SNSSItemData.LAB_KEY_3)

def set_all_rules(world: SNSSWorld) -> None:
    # In order for AP to generate an item layout that is actually possible for the player to complete,
    # we need to define rules for our Entrances and Locations.
    # Note: Regions do not have rules, the Entrances connecting them do!
    # We'll do entrances first, then locations, and then finally we set our victory condition.

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: SNSSWorld) -> None:
    # First, we need to actually grab our entrances. Luckily, there is a helper method for this.
    menu_to_low_wystern = world.get_entrance(SNSSEntranceData.MENU_TO_WYSTERN)
    low_wystern_to_central_tower = world.get_entrance(SNSSEntranceData.WYSTERN_TO_CENTRAL)
    central_tower_to_lab_1 = world.get_entrance(SNSSEntranceData.CENTRAL_TO_LAB_1)
    lab_1_to_lab_2 = world.get_entrance(SNSSEntranceData.LAB_1_TO_LAB_2)
    lab_1_to_lab_3 =world.get_entrance(SNSSEntranceData.LAB_1_TO_LAB_3)

    # Now, let's make some rules!
    # First, let's handle the transition from the overworld to the bottom right room,
    # which requires slashing a bush with the Sword.
    # For this, we need a rule that says "player has a Sword".
    # We can use a "Has"-type rule from the rule_builder module for this.
    can_open_b12f_north_door = Has(SNSSItemData.LAB_KEY_2)


    # Now we can set our "can_destroy_bush" rule to the entrance which requires slashing a bush to clear the path.
    # The easiest way to do this is by calling world.set_rule, which works for both Locations and Entrances.
    world.set_rule(lab_1_to_lab_2, can_open_b12f_north_door)

    # Conditions can also depend on event items.
    '''
    No events yet
    button_pressed = Has("Top Left Room Button Pressed")
    world.set_rule(right_room_to_final_boss_room, button_pressed)
    '''

    # Some entrance rules may only apply if the player enabled certain options.
    # In our case, if the hammer option is enabled, we need to add the Hammer requirement to the Entrance from
    # Overworld to the Top Middle Room.
    # Just for testing, put final technique to require the last entrance
    if world.options.deep_labyrinth_access:
        lab_3_to_deep_labyrinth = world.get_entrance(SNSSEntranceData.B50F_TO_DEEP_LAB)
        has_final_technique = Has(SNSSItemData.TECH_SWD_ZANTETSU_BLADE)
        world.set_rule(lab_3_to_deep_labyrinth, has_final_technique)

    # So far, we've been using "Has" from the Rule Builder to make our rules.
    # There is another way to make rules that you will see in a lot of older worlds.
    # A rule can just be a function that takes a "state" argument and returns a bool.
    # As a demonstration of what that looks like, let's do it with our final Entrance rule:
    world.set_rule(lab_1_to_lab_3, lambda state: state.has(SNSSItemData.LAB_KEY_3, world.player))
    # This style is not really recommended anymore, though.
    # Notice how you have to explicitly capture world.player here so that the rule applies to the correct player?
    # Well, Rule Builder does this part for you, inside of world.set_rule.
    # This doesn't just result in shorter code, it also means you can define rules statically (at the module level).
    # APQuest opts to create its Rule objects locally, but just to show what this would look like,
    # we'll re-set the "Overworld to Top Left Room" rule to a constant defined at the top of this file:
    world.set_rule(lab_1_to_lab_3, HAS_LAB_KEY_3)

    # Beyond these structural advantages,
    # Rule Builder also allows the core AP code to do a lot of under-the-hood optimizations.
    # Rule Builder is quite comprehensive, and even if you have really esoteric rules,
    # you can make custom rules by subclassing CustomRule.


def set_all_location_rules(world: SNSSWorld) -> None:
    # Location rules work no differently from Entrance rules.
    # Most of our locations are chests that can simply be opened by walking up to them.
    # Thus, their logical requirements are covered by the Entrance rules of the Entrances that were required to
    # reach the region that the chest sits in.
    # However, our two enemies work differently.
    # Entering the room with the enemy is not enough, you also need to have enough combat items to be able to defeat it.
    # So, we need to set requirements on the Locations themselves.
    # Since combat is a bit more complicated, we'll use this chance to cover some advanced access rule concepts.

    # In "set_all_entrance_rules", we had a rule for a location that doesn't always exist.
    # In this case, we had to check for its existence (by checking the player's chosen options) before setting the rule.
    # Other times, you may have a situation where a location can have two different rules depending on the options.
    # In our case, the enemy in the right room has more health if hard mode is selected,
    # so ontop of the Sword, the player will either need one more health or a Shield in hard mode.
    # First, let's make our sword condition.
    # Testing logic with B13F chest (behind Yasha Spider)
    can_open_b13f_chest: Rule = Has(SNSSItemData.TECH_SWD_SHARP_DAGGER)

    # Next, we'll check whether hard mode has been chosen in the player options.
    '''
    Add deep labyrinth additional rule here, we don't have hard mode
    if world.options.hard_mode:
        # We'll make the condition for "Has a Shield or a Health Upgrade".
        # We can chain two "Has" conditions together with the | operator to make "Has Shield or has Health Upgrade".
        can_withstand_a_hit = Has("Shield") | Has("Health Upgrade")

        # Now, we chain this rule to our Sword rule.
        # Since we want both conditions to be true, in this case, we have to chain them in an "and" way.
        # For this, we can use the & operator.
        can_defeat_basic_enemy = can_defeat_basic_enemy & can_withstand_a_hit
        '''
    has_any_equipment = (
        Has(SNSSItemData.CRAFTLORD_RING) | 
        Has(SNSSItemData.CRAFTLORD_BRACER) |
        Has(SNSSItemData.CRAFTLORD_BOOTS) |
        Has(SNSSItemData.CRAFTLORD_AMULET)
    )

    # Finally, we set our rule onto the Right Room Eney Drop location.
    b13f_chest = world.get_location(SNSSLocationData.LAB_B13F_ROOM_CHEST)
    world.set_rule(b13f_chest, can_open_b13f_chest)

    # For the final boss, we also need to chain multiple conditions.
    # First of all, you always need a Sword and a Shield.
    # So far, we used the | and & operators to chain "Has" rules.
    # Instead, we can also use HasAny for an or-chain of items, or HasAll for an and-chain of items.
    well_equipped: Rule = HasAll(SNSSItemData.CRAFTLORD_AMULET, SNSSItemData.TECH_SWD_HOLY_BUSTER)
    
    # In hard mode, the player also needs both Health Upgrades to survive long enough to defeat the boss.
    # For this, we can use the optional "count" parameter for "Has".
    # Adding Progressive Technique rule like this?
    #has_progressive_sword = Has("Progressive Sword Technique", count=2)

    # Previously, we used an "if world.options.hard_mode" condition to check if we should apply the extra requirement.
    # However, if you're comfortable with boolean logic, there is another way.
    # OptionFilter is a rule component which isn't a "Rule" on its own, but when used in a boolean expression with
    # rules, it acts like True if the option has the specified value, and acts like False otherwise.
    deep_lab_is_off = OptionFilter(DeepLabyrinthAccess, False)

    # So with this option-checking rule component in hand, we can write our boss condition like this:
    '''
    Add conditions for reaching the final floor later
    can_defeat_final_boss = has_sword_and_shield & (hard_mode_is_off | has_both_health_upgrades)
    # If you're not as comfortable with boolean logic, it might be somewhat confusing why this is correct.
    # There is nothing wrong with using "if" conditions to check for options, if you find that easier to understand.

    # Finally, we apply the rule to our "Final Boss Defeated" event location.
    final_boss = world.get_location("Final Boss Defeated")
    world.set_rule(final_boss, can_defeat_final_boss)
    '''


def set_completion_condition(world: SNSSWorld) -> None:
    # Finally, we need to set a completion condition for our world, defining what the player needs to win the game.
    # For this, we can use world.set_completion_rule.
    # You can just set a completion condition directly like any other condition, referencing items the player receives:
    #world.set_completion_rule(HasAll("Sword", "Shield"))

    # In our case, we went for the Victory event design pattern (see create_events() in locations.py).
    # So lets undo what we just did, and instead set the completion condition to:
    world.set_completion_rule(Has("Victory"))


# One final comment about rules:
# If your world exclusively uses Rule Builder rules (like APQuest), it's worth trying CachedRuleBuilderWorld.
# CachedRuleBuilderWorld is a subclass of World that has a bunch of caching magic to make rules faster.
# Just have your world class subclass CachedRuleBuilderWorld instead of World:
#   class APQuestWorld(CachedRuleBuilderWorld): ...
# This may speed up your world, or it may make it slower.
# The exact factors are complex and not well understood, but there is no harm in trying it.
# Generate a few seeds and see if there is a noticeable difference!
# If you're wondering, author has checked: APQuest is too simple to see any benefits, so we'll stick with "World".
