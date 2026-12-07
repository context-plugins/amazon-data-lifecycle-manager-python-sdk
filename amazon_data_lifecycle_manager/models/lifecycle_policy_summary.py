from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type import PolicyTypeOrStr
from .enums.state import StateOrStr


class LifecyclePolicySummary(SdkBaseModel):
    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The identifier of the lifecycle policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the lifecycle policy."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The activation state of the lifecycle policy."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    policy_type: Optional[PolicyTypeOrStr] = Field(default=UNSET, alias="PolicyType")
    """The type of policy. EBS_SNAPSHOT_MANAGEMENT indicates that the policy manages the lifecycle of Amazon EBS
    snapshots. IMAGE_MANAGEMENT indicates that the policy manages the lifecycle of EBS-backed AMIs. EVENT_BASED_POLICY
    indicates that the policy automates cross-account snapshot copies for snapshots that are shared with your
    account."""

    default_policy: Optional[bool] = Field(default=UNSET, alias="DefaultPolicy")
    """[Default policies only] The type of default policy. Values include: VOLUME - Default policy for EBS snapshots
    INSTANCE - Default policy for EBS-backed AMIs"""


class LifecyclePolicySummaryDict(TypedDict):
    policy_id: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateOrStr]
    tags: NotRequired[dict[str, str]]
    policy_type: NotRequired[PolicyTypeOrStr]
    default_policy: NotRequired[bool]
