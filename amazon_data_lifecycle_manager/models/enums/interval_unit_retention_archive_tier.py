from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnitRetentionArchiveTier(str, Enum):
    """The unit of time in which to measure the Interval. For example, to retain a snapshots in the archive tier for 6
    months, specify Interval=6 and IntervalUnit=MONTHS."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


IntervalUnitRetentionArchiveTierOrStr: TypeAlias = Annotated[
    IntervalUnitRetentionArchiveTier | str, open_enum_validator(IntervalUnitRetentionArchiveTier)
]
