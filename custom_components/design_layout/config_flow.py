"""Configurazione di DesignLayout dall'interfaccia."""

from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import DOMAIN


class DesignLayoutConfigFlow(ConfigFlow, domain=DOMAIN):
    """Un solo passaggio di conferma: non serve inserire nulla."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Conferma e crea."""
        if user_input is None:
            return self.async_show_form(step_id="user")
        return self.async_create_entry(title="DesignLayout", data={})
