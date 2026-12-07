from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatePoliciesRequest(str, Enum):
    """The activation state of the lifecycle policy after creation."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatePoliciesRequestOrStr: TypeAlias = Annotated[StatePoliciesRequest | str, open_enum_validator(StatePoliciesRequest)]
