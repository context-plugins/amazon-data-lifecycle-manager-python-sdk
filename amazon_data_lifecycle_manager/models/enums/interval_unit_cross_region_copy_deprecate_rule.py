from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnitCrossRegionCopyDeprecateRule(str, Enum):
    """The unit of time in which to measure the Interval. For example, to deprecate a cross-Region AMI copy after 3
    months, specify Interval=3 and IntervalUnit=MONTHS."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


IntervalUnitCrossRegionCopyDeprecateRuleOrStr: TypeAlias = Annotated[
    IntervalUnitCrossRegionCopyDeprecateRule | str, open_enum_validator(IntervalUnitCrossRegionCopyDeprecateRule)
]
