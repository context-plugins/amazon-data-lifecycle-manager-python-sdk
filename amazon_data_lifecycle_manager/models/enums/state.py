from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    """The activation state of the lifecycle policy."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ERROR = "ERROR"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
