"""Comfort and Eco setpoints for Sikom thermostats.

The climate entity only shows and changes the setpoint of the active mode.
These two number entities let both setpoints be read and changed at any
time, the same way as in the Sikom app.
"""
from __future__ import annotations

import logging

from homeassistant.components.number import NumberDeviceClass, NumberEntity, NumberMode
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, PROP_TEMP_COMFORT, PROP_TEMP_ECO

_LOGGER = logging.getLogger(__name__)

# (property, unique id part, name suffix, icon)
SETPOINTS = (
    (PROP_TEMP_COMFORT, "comfort", "Comfort", "mdi:weather-sunny"),
    (PROP_TEMP_ECO, "eco", "Eco", "mdi:weather-night"),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[SikomSetpoint] = []
    for did in coordinator.device_map.get("climate", []):
        try:
            did_int = int(did)
        except (TypeError, ValueError):
            continue
        for prop, key, label, icon in SETPOINTS:
            entities.append(SikomSetpoint(coordinator, did_int, prop, key, label, icon))
    async_add_entities(entities)


class SikomSetpoint(CoordinatorEntity, NumberEntity):
    """The Comfort or Eco setpoint of one thermostat."""

    _attr_device_class = NumberDeviceClass.TEMPERATURE
    _attr_native_unit_of_measurement = UnitOfTemperature.CELSIUS
    _attr_native_min_value = 5.0
    _attr_native_max_value = 35.0
    # Sikom stores whole degrees
    _attr_native_step = 1.0
    _attr_mode = NumberMode.BOX

    def __init__(self, coordinator, device_id: int, prop: str, key: str, label: str, icon: str) -> None:
        super().__init__(coordinator)
        self._device_id = device_id
        self._prop = prop
        friendly = coordinator.name_map.get("climate", {}).get(device_id) or f"Sikom Thermostat {device_id}"
        self._device_name = friendly
        self._attr_name = f"{friendly} {label} temperatur"
        self._attr_unique_id = f"sikom_setpoint_{key}_{device_id}"
        self._attr_icon = icon

    @property
    def device_info(self) -> DeviceInfo:
        # Same identifiers and name as the climate entity, so both end up on one device
        return DeviceInfo(
            identifiers={(DOMAIN, f"device_{self._device_id}")},
            name=self._device_name,
            manufacturer="Sikom",
            model="Thermostat",
        )

    def _raw(self):
        data = self.coordinator.data or {}
        return data.get("props", {}).get((self._device_id, self._prop))

    @property
    def native_value(self) -> float | None:
        raw = self._raw()
        if raw is None:
            return None
        try:
            return float(str(raw).replace(",", ".").strip())
        except ValueError:
            return None

    @property
    def available(self) -> bool:
        return super().available and self.native_value is not None

    async def async_set_native_value(self, value: float) -> None:
        target = int(round(value))
        ok = await self.coordinator.client.set_property_with_confirm(self._device_id, self._prop, target)
        if not ok:
            _LOGGER.warning(
                "Sikom: %s ble ikke bekreftet for device %s (ønsket=%s)", self._prop, self._device_id, target
            )
            await self.coordinator.async_request_refresh()
            raise HomeAssistantError(
                f"Sikom bekreftet ikke {self._attr_name} = {target} °C. Prøv igjen eller sjekk Sikom-appen."
            )
        # Show the new value at once; the next AppView poll confirms it
        props = (self.coordinator.data or {}).get("props")
        if isinstance(props, dict):
            props[(self._device_id, self._prop)] = target
            self.coordinator.async_update_listeners()
        await self.coordinator.async_request_refresh()
