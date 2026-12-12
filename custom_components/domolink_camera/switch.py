"""Switch platform for DomoLink Camera (IR Night Vision, etc.)."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import async_sync_sidebar_panel
from .const import (
    CONF_SHOW_SIDEBAR_PANEL,
    DEFAULT_SHOW_SIDEBAR_PANEL,
    DOMAIN,
    NAME,
    VERSION,
)
from .manager import CameraManager

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up switch entities from DomoLink Camera manager."""
    mgr: CameraManager = hass.data[DOMAIN]["manager"]

    entities: list[SwitchEntity] = [DomoLinkCameraSidebarSwitch(entry)]
    for cam_info in mgr.get_cameras_list():
        if cam_info.get("capabilities", {}).get("night_vision"):
            entities.append(DomoLinkNightVisionSwitch(mgr, cam_info["id"]))

    async_add_entities(entities)

    def _refresh() -> None:
        current_ids = {e.camera_id for e in entities if hasattr(e, "camera_id")}
        for ent in entities:
            if ent.hass:
                ent.async_write_ha_state()
        new_entities = [
            DomoLinkNightVisionSwitch(mgr, c["id"])
            for c in mgr.get_cameras_list()
            if c["id"] not in current_ids and c.get("capabilities", {}).get("night_vision")
        ]
        if new_entities:
            entities.extend(new_entities)
            async_add_entities(new_entities)

    mgr.add_update_listener(_refresh)


class DomoLinkCameraSidebarSwitch(SwitchEntity):
    """Switch to show or hide the DomoLink Camera sidebar panel."""

    _attr_has_entity_name = True
    _attr_entity_category = EntityCategory.CONFIG
    _attr_icon = "mdi:dock-left"
    _attr_name = "Panneau Barre Latérale"

    def __init__(self, entry: ConfigEntry) -> None:
        """Initialize sidebar panel switch."""
        self._entry = entry
        self._attr_unique_id = f"{entry.entry_id}_show_sidebar_panel"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=NAME,
            manufacturer="SocrateMobile",
            model="DomoLink Camera Hub",
            sw_version=VERSION,
        )

    @property
    def is_on(self) -> bool:
        """Return True if the sidebar panel is enabled."""
        return bool(
            self._entry.options.get(
                CONF_SHOW_SIDEBAR_PANEL,
                self._entry.data.get(CONF_SHOW_SIDEBAR_PANEL, DEFAULT_SHOW_SIDEBAR_PANEL),
            )
        )

    async def _async_set_sidebar(self, enabled: bool) -> None:
        new_options = {**self._entry.options, CONF_SHOW_SIDEBAR_PANEL: enabled}
        self.hass.config_entries.async_update_entry(self._entry, options=new_options)
        async_sync_sidebar_panel(self.hass, self._entry)
        self.async_write_ha_state()

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Show the sidebar panel."""
        await self._async_set_sidebar(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Hide the sidebar panel."""
        await self._async_set_sidebar(False)


class DomoLinkNightVisionSwitch(SwitchEntity):
    """Switch to toggle camera infrared night vision."""

    _attr_has_entity_name = True
    _attr_icon = "mdi:weather-night"

    def __init__(self, manager: CameraManager, camera_id: str) -> None:
        """Initialize night vision switch."""
        self.manager = manager
        self.camera_id = camera_id
        self._attr_unique_id = f"{DOMAIN}_{camera_id}_night_vision"
        self._attr_name = "Vision Nocturne IR"

    @property
    def _cam(self) -> dict[str, Any]:
        """Resolve live camera configuration dictionary dynamically."""
        return self.manager.cameras.get(self.camera_id, {})

    @property
    def is_on(self) -> bool:
        """Return True if night vision is on."""
        return self._cam.get("night_vision", False)

    @property
    def device_info(self) -> DeviceInfo:
        """Return device info."""
        return DeviceInfo(
            identifiers={(DOMAIN, self.camera_id)},
            name=self._cam.get("name", "Caméra"),
            manufacturer="DomoLink",
            model=self._cam.get("driver", "YsxLite PPPP"),
            sw_version=VERSION,
        )

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn on night vision."""
        await self.manager.async_set_night_vision(self.camera_id, True)
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn off night vision."""
        await self.manager.async_set_night_vision(self.camera_id, False)
        self.async_write_ha_state()
