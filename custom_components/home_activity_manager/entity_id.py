"""Stable English entity IDs for Home Activity Manager entities."""

from __future__ import annotations

from homeassistant.helpers.entity import Entity
from homeassistant.util import slugify


class EnglishEntityIdMixin:
    """Assign stable, untranslated entity IDs based on the entity unique ID."""

    def _set_english_entity_id(self: Entity, domain: str) -> None:
        unique_id = self.unique_id
        if unique_id is None:
            raise ValueError("HAM entities must have a unique ID")
        self.entity_id = f"{domain}.{slugify(unique_id)}"
