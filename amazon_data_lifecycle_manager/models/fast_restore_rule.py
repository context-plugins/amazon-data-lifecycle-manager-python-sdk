from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit_fast_restore_rule import IntervalUnitFastRestoreRuleOrStr


class FastRestoreRule(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of snapshots to be enabled with fast snapshot restore."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The amount of time to enable fast snapshot restore. The maximum is 100 years. This is equivalent to 1200 months,
    5200 weeks, or 36500 days."""

    interval_unit: Optional[IntervalUnitFastRestoreRuleOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The unit of time for enabling fast snapshot restore."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones in which to enable fast snapshot restore."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The Availability Zone Ids in which to enable fast snapshot restore."""


class FastRestoreRuleDict(TypedDict):
    count: NotRequired[int]
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitFastRestoreRuleOrStr]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
