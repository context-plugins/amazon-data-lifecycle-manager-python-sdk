from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit import IntervalUnitOrStr


class CrossRegionCopyRetainRule(SdkBaseModel):
    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The amount of time to retain a cross-Region snapshot or AMI copy. The maximum is 100 years. This is equivalent to
    1200 months, 5200 weeks, or 36500 days."""

    interval_unit: Optional[IntervalUnitOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The unit of time for time-based retention. For example, to retain a cross-Region copy for 3 months, specify
    Interval=3 and IntervalUnit=MONTHS."""


class CrossRegionCopyRetainRuleDict(TypedDict):
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitOrStr]
