from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit_cross_region_copy_deprecate_rule import IntervalUnitCrossRegionCopyDeprecateRuleOrStr


class CrossRegionCopyDeprecateRule(SdkBaseModel):
    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The period after which to deprecate the cross-Region AMI copies. The period must be less than or equal to the
    cross-Region AMI copy retention period, and it can't be greater than 10 years. This is equivalent to 120 months, 520
    weeks, or 3650 days."""

    interval_unit: Optional[IntervalUnitCrossRegionCopyDeprecateRuleOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The unit of time in which to measure the Interval. For example, to deprecate a cross-Region AMI copy after 3
    months, specify Interval=3 and IntervalUnit=MONTHS."""


class CrossRegionCopyDeprecateRuleDict(TypedDict):
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitCrossRegionCopyDeprecateRuleOrStr]
