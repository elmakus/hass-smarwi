"""Integer setting rounding contract with an offline fake setter."""

from types import SimpleNamespace
from typing import cast
from unittest.mock import AsyncMock

import pytest
from homeassistant.components.number.services import _async_set_value
from homeassistant.exceptions import ServiceValidationError

from custom_components.smarwi.device import FinetuneSetting, SmarwiDevice
from custom_components.smarwi.number import (
    SETTINGS_ENTITY_DESCRIPTIONS,
    SmarwiConfigNumber,
)


def setting_entity():
    """Build the real setting entity with an offline setter."""
    setter = AsyncMock()
    device = SimpleNamespace(
        id="offline_fixture",
        basic_device_info={},
        finetune_settings=SimpleNamespace(async_set=setter),
    )
    description = next(
        item
        for item in SETTINGS_ENTITY_DESCRIPTIONS
        if item.key == FinetuneSetting.CLOSED_POSITION.name
    )
    entity = SmarwiConfigNumber(cast(SmarwiDevice, device), description)
    entity.entity_id = "number.offline_closed_position"
    return entity, setter


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (-20.0, -20),
        (-2.7, -3),
        (-2.5, -3),
        (-2.3, -2),
        (-0.5, -1),
        (0.0, 0),
        (0.49999999999999994, 0),
        (0.5, 1),
        (2.3, 2),
        (2.5, 3),
        (2.7, 3),
        (20.0, 20),
    ],
)
async def test_setting_rounds_to_nearest_integer(value, expected):
    """Round to nearest with half values away from zero."""
    entity, setter = setting_entity()
    await entity.async_set_native_value(value)
    setter.assert_awaited_once_with(FinetuneSetting.CLOSED_POSITION, expected)
    assert type(setter.await_args.args[1]) is int


@pytest.mark.parametrize("value", [-20.1, 20.1])
async def test_native_service_preserves_range_validation(value):
    """Reject out-of-range requests at the native service boundary."""
    entity, setter = setting_entity()
    with pytest.raises(ServiceValidationError):
        await _async_set_value(entity, SimpleNamespace(data={"value": value}))
    setter.assert_not_awaited()


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
async def test_nonfinite_input_never_reaches_setter(value):
    """Reject nonfinite inputs without forwarding them."""
    entity, setter = setting_entity()
    with pytest.raises((ValueError, OverflowError)):
        await entity.async_set_native_value(value)
    setter.assert_not_awaited()
