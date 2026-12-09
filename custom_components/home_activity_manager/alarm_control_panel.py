"""Alarm-control-panel proxy for Home Activity Manager."""

from __future__ import annotations

from homeassistant.components.alarm_control_panel import (
    AlarmControlPanelEntity,
    AlarmControlPanelEntityFeature,
    AlarmControlPanelState,
    CodeFormat,
)
from homeassistant.components.alarm_control_panel.const import (
    ATTR_CHANGED_BY,
    ATTR_CODE_ARM_REQUIRED,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import CONF_ALARM_CONTROL_PANEL_ENTITY
from .entity_proxy import (
    EntityProxyMixin,
    remove_proxy_entity,
    use_source_entity_on_appliance,
)
from .runtime import ApplianceRuntime, entry_runtimes


class ApplianceAlarmControlPanelProxy(
    EntityProxyMixin, AlarmControlPanelEntity
):
    """Mirror an alarm panel and forward its supported control services."""

    def __init__(self, runtime: ApplianceRuntime, entry: ConfigEntry) -> None:
        self._init_proxy(
            runtime,
            entry,
            runtime.config[CONF_ALARM_CONTROL_PANEL_ENTITY],
            "alarm_control_panel",
            "alarm_control_panel_proxy",
        )

    @property
    def alarm_state(self) -> AlarmControlPanelState | str | None:
        state = self._source_state
        if state is None:
            return None
        try:
            return AlarmControlPanelState(state.state)
        except ValueError:
            return state.state

    @property
    def supported_features(self) -> AlarmControlPanelEntityFeature:
        state = self._source_attribute("supported_features")
        if not isinstance(state, int) or isinstance(state, bool):
            return AlarmControlPanelEntityFeature(0)
        return AlarmControlPanelEntityFeature(state)

    @property
    def code_format(self) -> CodeFormat | None:
        value = self._source_attribute("code_format")
        try:
            return CodeFormat(value) if value is not None else None
        except ValueError:
            return None

    @property
    def changed_by(self) -> str | None:
        value = self._source_attribute(ATTR_CHANGED_BY)
        return value if isinstance(value, str) else None

    @property
    def code_arm_required(self) -> bool:
        value = self._source_attribute(ATTR_CODE_ARM_REQUIRED)
        return value if isinstance(value, bool) else True

    @property
    def extra_state_attributes(self) -> dict[str, str]:
        return {"source_entity": self._source_entity_id}

    async def async_alarm_disarm(self, code: str | None = None) -> None:
        await self._async_forward_alarm("alarm_disarm", code)

    async def async_alarm_arm_home(self, code: str | None = None) -> None:
        await self._async_forward_alarm("alarm_arm_home", code)

    async def async_alarm_arm_away(self, code: str | None = None) -> None:
        await self._async_forward_alarm("alarm_arm_away", code)

    async def async_alarm_arm_night(self, code: str | None = None) -> None:
        await self._async_forward_alarm("alarm_arm_night", code)

    async def async_alarm_arm_vacation(self, code: str | None = None) -> None:
        await self._async_forward_alarm("alarm_arm_vacation", code)

    async def async_alarm_arm_custom_bypass(
        self, code: str | None = None
    ) -> None:
        await self._async_forward_alarm("alarm_arm_custom_bypass", code)

    async def async_alarm_trigger(self, code: str | None = None) -> None:
        await self._async_forward_alarm("alarm_trigger", code)

    async def async_added_to_hass(self) -> None:
        await self._subscribe_to_runtime()

    async def _async_forward_alarm(
        self, service: str, code: str | None
    ) -> None:
        service_data = {"code": code} if code is not None else None
        await self._async_forward(
            "alarm_control_panel", service, service_data
        )


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Associate or proxy the selected alarm panel."""
    registry = er.async_get(hass)
    for runtime in entry_runtimes(entry):
        appliance_id = getattr(runtime, "appliance_id", entry.entry_id)
        source_entity_id = runtime.config.get(CONF_ALARM_CONTROL_PANEL_ENTITY)
        if source_entity_id and use_source_entity_on_appliance(
            hass, entry, runtime, source_entity_id
        ):
            remove_proxy_entity(registry, "alarm_control_panel", appliance_id)
            continue
        if source_entity_id:
            async_add_entities([ApplianceAlarmControlPanelProxy(runtime, entry)])
            continue
        remove_proxy_entity(registry, "alarm_control_panel", appliance_id)
