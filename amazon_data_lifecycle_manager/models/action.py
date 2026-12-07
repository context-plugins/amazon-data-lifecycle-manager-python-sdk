from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cross_region_copy_action import CrossRegionCopyAction, CrossRegionCopyActionDict


class Action(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive name for the action."""

    cross_region_copy: list[CrossRegionCopyAction] = Field(alias="CrossRegionCopy")
    """The rule for copying shared snapshots across Regions."""


class ActionDict(TypedDict):
    name: str
    cross_region_copy: list[CrossRegionCopyActionDict]
