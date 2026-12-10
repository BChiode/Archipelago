from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, FreeText


# In this file, we define the options the player can pick.
# The most common types of options are Toggle, Range and Choice.

# Options will be in the game's template yaml.
# They will be represented by checkboxes, sliders etc. on the game's options page on the website.
# (Note: Options can also be made invisible from either of these places by overriding Option.visibility.
#  APQuest doesn't have an example of this, but this can be used for secret / hidden / advanced options.)

# For further reading on options, you can also read the Options API Document:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/options%20api.md


# The first type of Option we'll discuss is the Toggle.
# A toggle is an option that can either be on or off. This will be represented by a checkbox on the website.
# The default for a toggle is "off".
# If you want a toggle to be on by default, you can use the "DefaultOnToggle" class instead of the "Toggle" class.

# Adds small key for testing
class DeepLabyrinthAccess(Toggle):
    """
    Includes floors B51F-B100F of Labyrinth
    """
  # The docstring of an option is used as the description on the website and in the template yaml.

    # You'll also want to set a display name, which will determine what the option is called on the website.

    display_name = "Deep Labyrinth Access"

class ProgressiveSwordTech(Toggle):
    """
    Sword Techniques are received as Progressive Sword Technique
    You earn the swords following the main story order:
    Novice Knife -> Iron Saber -> Sharp Dagger -> ... -> Holy Buster
    (Post game weapons not accounted for yet)

    False: each technique is earned by itself, without any order
    
    """

    display_name = "Progressive Sword Technique"


# A Range is a numeric option with a min and max value. This will be represented by a slider on the website.
# No range yet, need to test what can be used

# A Choice is an option with multiple discrete choices. This will be represented by a dropdown on the website.
class GuardianBeast(Choice):
    """
    Choose which Guardian Beast will acompany the protagonist in the game.
    """

    display_name = "Guardian Beast"
    option_zantek = 0
    option_rasho = 1
    option_sugar = 2
    option_kutty = 3

    # Choice options must define an explicit default value.
    default = option_zantek

    # For choices, you can also define aliases.
    # For example, we could make it so "player_sprite: kitty" resolves to "player_sprite: cat" like this:
    alias_robot = option_zantek

class ExpMultiplier(Choice):
    """
    Set the experience multiplier for the game.
    This applies for every enemy defeated, with Bonus EXP matching the final value of the multiplier.
    """
    display_name = "EXP Gain Multiplier"
    option_vanilla = 0
    option_2x = 1
    option_4x = 2
    default = option_vanilla

class TecMultiplier(Choice):
    """
    Set the TEC gain multiplier for the game.
    TEC is the weapon "experience" you earn by hitting enemies with your weapon.
    For vanilla, every hit earns 0.5 TEC, so every 2 hits increase your weapon's level by 1.
    """
    display_name = "TEC Gain Multiplier"
    option_vanilla = 0
    option_2x = 1
    option_4x = 2
    default = option_vanilla

# Free text grabbed from other implementations, allow free writing for names
class ProtagonistName(FreeText):
    """
    Set the name of the protagonist in the game. Max length is 12 characters.
    Protagonist option is chosen at the start of a new game.
    """

    display_name = "Protagonist Name"
    max_length = 12
    min_length = 1


class GuardianBeastName(FreeText):
    """
    Set the name of the Guardian Beast in the game. Max length is 12 characters.
    """

    display_name = "Guardian Beast Name"
    max_length = 12
    min_length = 1
    default = "Zantek"



# We must now define a dataclass inheriting from PerGameCommonOptions that we put all our options in.
# This is in the format "option_name_in_snake_case: OptionClassName".
@dataclass
class SNSSOptions(PerGameCommonOptions):
    protagonist_name: ProtagonistName
    guardian_beast: GuardianBeast
    guardian_beast_name: GuardianBeastName
    deep_labyrinth_access: DeepLabyrinthAccess
    exp_multiplier: ExpMultiplier
    tec_multiplier: TecMultiplier

# If we want to group our options by similar type, we can do so as well. This looks nice on the website.
option_groups = [
    OptionGroup(
        "General Options",
        options=[
            ProtagonistName,
            GuardianBeast,
            GuardianBeastName,
        ],
    ),
    OptionGroup(
        "Gameplay Options",
        options=[
            DeepLabyrinthAccess,
            ExpMultiplier,
            TecMultiplier,
        ],
    ),
]

# Finally, we can define some option presets if we want the player to be able to quickly choose a specific "mode".
option_presets = {
    "Cleru/Sugar Vanilla without Deep Labyrinth": {
        "protagonist_name": "Cleru",
        "guardian_beast": GuardianBeast.option_sugar,
        "guardian_beast_name": "Sugar",
        "deep_labyrinth_access": False,
        "exp_multiplier": ExpMultiplier.option_vanilla,
        "tec_multiplier": TecMultiplier.option_vanilla,
    },
    "Pratty/Zantek Speedrun": {
        "protagonist_name": "Pratty",
        "guardian_beast": GuardianBeast.alias_robot,
        "guardian_beast_name": "Zantek",
        "deep_labyrinth_access": True,
        "exp_multiplier": ExpMultiplier.option_4x,
        "tec_multiplier": TecMultiplier.option_4x,
    },
}
