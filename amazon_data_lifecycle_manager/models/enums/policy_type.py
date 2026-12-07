from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyType(str, Enum):
    """The type of policy. EBS_SNAPSHOT_MANAGEMENT indicates that the policy manages the lifecycle of Amazon EBS
    snapshots. IMAGE_MANAGEMENT indicates that the policy manages the lifecycle of EBS-backed AMIs. EVENT_BASED_POLICY
    indicates that the policy automates cross-account snapshot copies for snapshots that are shared with your
    account."""

    EBS_SNAPSHOT_MANAGEMENT = "EBS_SNAPSHOT_MANAGEMENT"
    IMAGE_MANAGEMENT = "IMAGE_MANAGEMENT"
    EVENT_BASED_POLICY = "EVENT_BASED_POLICY"

    __str__ = str.__str__


PolicyTypeOrStr: TypeAlias = Annotated[PolicyType | str, open_enum_validator(PolicyType)]
