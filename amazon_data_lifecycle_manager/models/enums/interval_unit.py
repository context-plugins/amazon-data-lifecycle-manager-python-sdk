from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnit(str, Enum):
    """The unit of time for time-based retention. For example, to retain a cross-Region copy for 3 months, specify
    Interval=3 and IntervalUnit=MONTHS."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


IntervalUnitOrStr: TypeAlias = Annotated[IntervalUnit | str, open_enum_validator(IntervalUnit)]
