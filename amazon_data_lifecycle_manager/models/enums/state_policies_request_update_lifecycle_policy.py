from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatePoliciesRequestUpdateLifecyclePolicy(str, Enum):
    """The desired activation state of the lifecycle policy after creation."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatePoliciesRequestUpdateLifecyclePolicyOrStr: TypeAlias = Annotated[
    StatePoliciesRequestUpdateLifecyclePolicy | str, open_enum_validator(StatePoliciesRequestUpdateLifecyclePolicy)
]
