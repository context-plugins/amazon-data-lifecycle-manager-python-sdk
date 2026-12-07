from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyTypePolicyDetails(str, Enum):
    """The type of policy. Specify EBS_SNAPSHOT_MANAGEMENT to create a lifecycle policy that manages the lifecycle of
    Amazon EBS snapshots. Specify IMAGE_MANAGEMENT to create a lifecycle policy that manages the lifecycle of EBS-backed
    AMIs. Specify EVENT_BASED_POLICY to create an event-based policy that performs specific actions when a defined event
    occurs in your Amazon Web Services account. The default is EBS_SNAPSHOT_MANAGEMENT."""

    EBS_SNAPSHOT_MANAGEMENT = "EBS_SNAPSHOT_MANAGEMENT"
    IMAGE_MANAGEMENT = "IMAGE_MANAGEMENT"
    EVENT_BASED_POLICY = "EVENT_BASED_POLICY"

    __str__ = str.__str__


PolicyTypePolicyDetailsOrStr: TypeAlias = Annotated[
    PolicyTypePolicyDetails | str, open_enum_validator(PolicyTypePolicyDetails)
]
