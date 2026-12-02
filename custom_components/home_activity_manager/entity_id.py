"""Stable English entity IDs for Home Activity Manager entities."""

from __future__ import annotations

from homeassistant.util import slugify


class EnglishEntityIdMixin:
    """Suggest stable English entity ID suffixes for Home Assistant."""

    _ham_suggested_object_id: str | None = None

    def _set_english_entity_id(self, capability: str) -> None:
        object_id = slugify(capability)
        if not object_id:
            raise ValueError("HAM entities must have a non-empty capability")
        self._ham_suggested_object_id = object_id

    @property
    def suggested_object_id(self) -> str | None:
        """Return the English capability suffix for Home Assistant to use."""
        return self._ham_suggested_object_id
