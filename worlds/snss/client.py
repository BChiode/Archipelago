import asyncio
import json
import logging
import pkgutil
from typing import TYPE_CHECKING

from NetUtils import ClientStatus
from Options import Toggle
from Utils import async_start

from .._bizhawk import ConnectorError, RequestFailedError, guarded_write, read, write
from .._bizhawk.client import BizHawkClient
from .locations import LocationData, all_locations, events

if TYPE_CHECKING:
    from .._bizhawk.context import BizHawkClientContext, BizHawkClientCommandProcessor

logger = logging.getLogger("Client")


def get_version() -> str:
    return json.loads(pkgutil.get_data(__name__, "archipelago.json").decode())["world_version"]

class SNSSClient(BizHawkClient):
    game = "Summon Night Swordcraft Story"
    system = "GBA"
    patch_suffix = ".apsnss"
    location_by_id: dict[int, LocationData]
    room: int
    event_data = list(map(lambda e: (e[0], 1, "EWRAM"), events.keys()))
    events_sent = set()
    player_name: str | None
    seed_verify = False
    version_checked = False


## TODO Make the rest of the Client file