"""Use the installed HA fixture package (legacy only for the minimum HA matrix)."""

from importlib.util import find_spec

if find_spec("pytest_homeassistant") is not None:
    from pytest_homeassistant.common import MockConfigEntry, async_fire_time_changed
else:
    from pytest_homeassistant_custom_component.common import (
        MockConfigEntry,
        async_fire_time_changed,
    )

__all__ = ["MockConfigEntry", "async_fire_time_changed", "device_identifiers"]


def device_identifiers(device_info):
    """Read identifiers from old dict and newer dataclass DeviceInfo objects."""
    if isinstance(device_info, dict):
        return device_info["identifiers"]
    return device_info.identifiers
