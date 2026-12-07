from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnitFastRestoreRule(str, Enum):
    """The unit of time for enabling fast snapshot restore."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


IntervalUnitFastRestoreRuleOrStr: TypeAlias = Annotated[
    IntervalUnitFastRestoreRule | str, open_enum_validator(IntervalUnitFastRestoreRule)
]
