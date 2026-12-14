"""What the Banjo-Tooie PC port (BanjoTooieRecompiled with its built-in
Archipelago client) supports, so a seed made for it can always be finished.

The port reads the game's own memory instead of running the AP ROM patch, so
it can't do what only the patch did. Generation therefore:

- refuses the options whose locations the port can't detect yet, or whose
  game changes only the patch made (check_port_options);
- keeps anything that matters out of the locations a default seed has but
  the port can't detect yet (exclude_port_locations): they get filler only.
"""
from typing import TYPE_CHECKING

from BaseClasses import LocationProgressType
from Options import OptionError

from .Names import locationName

if TYPE_CHECKING:
    from . import BanjoTooieWorld


# (option, values the port supports, why the others aren't)
_SUPPORTED_VALUES = (
    ("nestsanity", {0}, "nests aren't detected yet"),
    ("randomize_signposts", {0}, "signposts aren't detected yet"),
    ("randomize_warp_pads", {0}, "warp pads aren't detected yet"),
    ("randomize_silos", {0}, "Isle o' Hags silos aren't detected yet"),
    ("randomize_stations", {0}, "train switches aren't detected yet"),
    ("randomize_chuffy", {0}, "Chuffy isn't handled yet"),
    ("randomize_stop_n_swap", {0}, "Stop 'n' Swop isn't handled yet"),
    ("randomize_dino_roar", {0}, "the Baby T-Rex roar isn't detected yet"),
    ("randomize_worlds", {0}, "the world order can't be changed yet"),
    ("randomize_world_entrance_loading_zones", {0}, "loading zones can't be changed yet"),
    ("randomize_boss_loading_zones", {0}, "loading zones can't be changed yet"),
    ("jamjars_silo_costs", {0}, "silo costs can't be changed yet"),
    ("backdoors", {0}, "the backdoors can't be opened yet"),
    ("open_gi_frontdoor", {0}, "Grunty Industries' front door can't be opened yet"),
    ("skip_klungo", {0}, "Klungo can't be skipped yet"),
    ("egg_behaviour", {0, 2}, "only Blue Eggs at the start, or progressive eggs, are supported"),
)

# Locations in every seed that the port can't detect yet.
_UNDETECTED_LOCATIONS = (
    locationName.SKIVWQ, locationName.SKIVF1, locationName.SKIVF2,
    locationName.SKIVF3, locationName.SKIVF5, locationName.SKIVOU,
    locationName.GOGGLES, locationName.SCRAT,
    locationName.YMEGGH, locationName.PMEGGH, locationName.BMEGGH,
    locationName.PMEGG, locationName.BMEGG, locationName.IKEY,
)


def check_port_options(world: "BanjoTooieWorld") -> None:
    problems = []
    for option_name, supported, why in _SUPPORTED_VALUES:
        option = getattr(world.options, option_name)
        if option.value not in supported:
            problems.append(f"{option_name}: {option.current_key} ({why})")
    if problems:
        raise OptionError(
            f"{world.player_name}: these options aren't supported by the Banjo-Tooie PC port yet: "
            + "; ".join(problems)
        )


def exclude_port_locations(world: "BanjoTooieWorld") -> None:
    for name in _UNDETECTED_LOCATIONS:
        try:
            location = world.get_location(name)
        except KeyError:
            continue
        if location.item is None:
            location.progress_type = LocationProgressType.EXCLUDED
