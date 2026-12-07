from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit_retain_rule import IntervalUnitRetainRuleOrStr


class RetainRule(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of snapshots to retain for each volume, up to a maximum of 1000. For example if you want to retain a
    maximum of three snapshots, specify 3. When the fourth snapshot is created, the oldest retained snapshot is deleted,
    or it is moved to the archive tier if you have specified an ArchiveRule."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The amount of time to retain each snapshot. The maximum is 100 years. This is equivalent to 1200 months, 5200
    weeks, or 36500 days."""

    interval_unit: Optional[IntervalUnitRetainRuleOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The unit of time for time-based retention. For example, to retain snapshots for 3 months, specify Interval=3 and
    IntervalUnit=MONTHS. Once the snapshot has been retained for 3 months, it is deleted, or it is moved to the archive
    tier if you have specified an ArchiveRule."""


class RetainRuleDict(TypedDict):
    count: NotRequired[int]
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitRetainRuleOrStr]
