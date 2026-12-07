from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalUnitCreateRule(str, Enum):
    """The interval unit."""

    HOURS = "HOURS"

    __str__ = str.__str__


IntervalUnitCreateRuleOrStr: TypeAlias = Annotated[
    IntervalUnitCreateRule | str, open_enum_validator(IntervalUnitCreateRule)
]
