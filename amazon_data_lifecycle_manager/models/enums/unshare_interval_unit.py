from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnshareIntervalUnit(str, Enum):
    """The unit of time for the automatic unsharing interval."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


UnshareIntervalUnitOrStr: TypeAlias = Annotated[UnshareIntervalUnit | str, open_enum_validator(UnshareIntervalUnit)]
