from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit_deprecate_rule import IntervalUnitDeprecateRuleOrStr


class DeprecateRule(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """If the schedule has a count-based retention rule, this parameter specifies the number of oldest AMIs to
    deprecate. The count must be less than or equal to the schedule's retention count, and it can't be greater than
    1000."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """If the schedule has an age-based retention rule, this parameter specifies the period after which to deprecate
    AMIs created by the schedule. The period must be less than or equal to the schedule's retention period, and it can't
    be greater than 10 years. This is equivalent to 120 months, 520 weeks, or 3650 days."""

    interval_unit: Optional[IntervalUnitDeprecateRuleOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The unit of time in which to measure the Interval."""


class DeprecateRuleDict(TypedDict):
    count: NotRequired[int]
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitDeprecateRuleOrStr]
