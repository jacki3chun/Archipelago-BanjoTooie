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
    ("signpost_hints", {0}, "hint text on signposts isn't shown yet"),
    ("extra_cheats", {0}, "the extra cheats aren't in the port yet"),
)

# Locations in every seed that the port can't detect yet.
_UNDETECTED_LOCATIONS: tuple = ()


def check_port_options(world: "BanjoTooieWorld") -> None:
    problems = []
    for option_name, supported, why in _SUPPORTED_VALUES:
        option = getattr(world.options, option_name)
        if option.value not in supported:
            problems.append(f"{option_name}: {option.current_key} ({why})")
    # Traps: only the Golden Egg Nest has its effect in the port so far.
    if world.options.max_traps.value > 0:
        for option_name in ("trip_trap_weight", "slip_trap_weight", "transform_trap_weight",
                            "squish_trap_weight", "tip_trap_weight"):
            option = getattr(world.options, option_name)
            if option.value > 0:
                problems.append(f"{option_name}: {option.value} (only Golden Egg Nest traps work so far)")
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
