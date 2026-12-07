from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnitRetainRule(str, Enum):
    """The unit of time for time-based retention. For example, to retain snapshots for 3 months, specify Interval=3 and
    IntervalUnit=MONTHS. Once the snapshot has been retained for 3 months, it is deleted, or it is moved to the archive
    tier if you have specified an ArchiveRule."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


IntervalUnitRetainRuleOrStr: TypeAlias = Annotated[
    IntervalUnitRetainRule | str, open_enum_validator(IntervalUnitRetainRule)
]
