from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateGetLifecyclePolicies(str, Enum):
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ERROR = "ERROR"

    __str__ = str.__str__


StateGetLifecyclePoliciesOrStr: TypeAlias = Annotated[
    StateGetLifecyclePolicies | str, open_enum_validator(StateGetLifecyclePolicies)
]
