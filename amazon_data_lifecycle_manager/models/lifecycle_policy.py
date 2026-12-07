from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr
from .policy_details import PolicyDetails, PolicyDetailsDict


class LifecyclePolicy(SdkBaseModel):
    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The identifier of the lifecycle policy."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the lifecycle policy."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The activation state of the lifecycle policy."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The description of the status."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role used to run the operations specified by the lifecycle policy."""

    date_created: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DateCreated")
    """The local date and time when the lifecycle policy was created."""

    date_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DateModified")
    """The local date and time when the lifecycle policy was last modified."""

    policy_details: Optional[PolicyDetails] = Field(default=UNSET, alias="PolicyDetails")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the policy."""

    default_policy: Optional[bool] = Field(default=UNSET, alias="DefaultPolicy")
    """Indicates whether the policy is a default lifecycle policy or a custom lifecycle policy. true - the policy is a
    default policy. false - the policy is a custom policy."""


class LifecyclePolicyDict(TypedDict):
    policy_id: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateOrStr]
    status_message: NotRequired[str]
    execution_role_arn: NotRequired[str]
    date_created: NotRequired[RFC3339DateTime]
    date_modified: NotRequired[RFC3339DateTime]
    policy_details: NotRequired[PolicyDetailsDict]
    tags: NotRequired[dict[str, str]]
    policy_arn: NotRequired[str]
    default_policy: NotRequired[bool]
