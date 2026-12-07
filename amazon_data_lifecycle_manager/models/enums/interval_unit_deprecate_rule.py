from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnitDeprecateRule(str, Enum):
    """The unit of time in which to measure the Interval."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


IntervalUnitDeprecateRuleOrStr: TypeAlias = Annotated[
    IntervalUnitDeprecateRule | str, open_enum_validator(IntervalUnitDeprecateRule)
]
