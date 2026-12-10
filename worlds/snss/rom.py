import struct
from dataclasses import dataclass
from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification
from settings import get_settings
from worlds.Files import APProcedurePatch, APTokenMixin, APTokenTypes

#from .constants import EXTERNAL_ITEM_MAP, WIND_CRESTS, TMCEvent, TMCFlagGroup, TMCItem, TMCLocation
#from .options import ExpMultiplier, TecMultiplier

if TYPE_CHECKING:
    from . import SNSSWorld

class SNSSProcedurePatch(APProcedurePatch, APTokenMixin):
    game = "Summon Night Swordcraft Story"
    hash = "3FA7E703D48E070D9C762C2404E91A566A50166E"
    patch_file_extension = ".apsnss"
    gba_file_extension = ".gba"

    procedure = [("apply_bsdiff4", ["base_patch.bsdiff4"]), ("apply_tokens", ["token_data.bin"])]

    @classmethod
    def get_source_data(cls) -> bytes:
        with open(get_settings().snss_options.rom_file, "rb") as infile:
            base_rom_bytes = bytes(infile.read())

        return base_rom_bytes

    def __init__(self, world: "SNSSWorld"):
        super().__init__(world)
        self.world = world


def write_tokens(world: "SNSSWorld", patch: APProcedurePatch) -> None:

    options = world.options


    # Add EXP and TEC multipliers if not vanilla
    xpmult = options.exp_multiplier.value
    tecmult = options.tec_multiplier.value
  
    if xpmult > 0:
        patch.write_token(
            APTokenTypes.WRITE, 
            0x2FBA0, 
            struct.pack("<H", 0x0805 | ((16 - xpmult) << 6)))
        
    if tecmult > 0:
        patch.write_token(
            APTokenTypes.WRITE, 
            0x1A108, 
            struct.pack("<H", 0x0012 | ((tecmult - 1) << 6)))


## TODO Make the rest of ROM file