from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_region_copy_target import CrossRegionCopyTarget, CrossRegionCopyTargetDict
from .enums.state_policies_request_update_lifecycle_policy import StatePoliciesRequestUpdateLifecyclePolicyOrStr
from .exclusions import Exclusions, ExclusionsDict
from .policy_details import PolicyDetails, PolicyDetailsDict


class PoliciesRequestUpdateLifecyclePolicy(SdkBaseModel):
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role used to run the operations specified by the lifecycle policy."""

    state: Optional[StatePoliciesRequestUpdateLifecyclePolicyOrStr] = Field(default=UNSET, alias="State")
    """The desired activation state of the lifecycle policy after creation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the lifecycle policy."""

    policy_details: Optional[PolicyDetails] = Field(default=UNSET, alias="PolicyDetails")
    create_interval: Optional[int] = Field(default=UNSET, alias="CreateInterval")
    """[Default policies only] Specifies how often the policy should run and create snapshots or AMIs. The creation
    frequency can range from 1 to 7 days."""

    retain_interval: Optional[int] = Field(default=UNSET, alias="RetainInterval")
    """[Default policies only] Specifies how long the policy should retain snapshots or AMIs before deleting them. The
    retention period can range from 2 to 14 days, but it must be greater than the creation frequency to ensure that the
    policy retains at least 1 snapshot or AMI at any given time."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="CopyTags")
    """[Default policies only] Indicates whether the policy should copy tags from the source resource to the snapshot or
    AMI."""

    extend_deletion: Optional[bool] = Field(default=UNSET, alias="ExtendDeletion")
    """[Default policies only] Defines the snapshot or AMI retention behavior for the policy if the source volume or
    instance is deleted, or if the policy enters the error, disabled, or deleted state. By default
    (ExtendDeletion=false): If a source resource is deleted, Amazon Data Lifecycle Manager will continue to delete
    previously created snapshots or AMIs, up to but not including the last one, based on the specified retention period.
    If you want Amazon Data Lifecycle Manager to delete all snapshots or AMIs, including the last one, specify true. If
    a policy enters the error, disabled, or deleted sta"""

    cross_region_copy_targets: Optional[list[CrossRegionCopyTarget]] = Field(
        default=UNSET, alias="CrossRegionCopyTargets"
    )
    """[Default policies only] Specifies destination Regions for snapshot or AMI copies. You can specify up to 3
    destination Regions. If you do not want to create cross-Region copies, omit this parameter."""

    exclusions: Optional[Exclusions] = Field(default=UNSET, alias="Exclusions")


class PoliciesRequestUpdateLifecyclePolicyDict(TypedDict):
    execution_role_arn: NotRequired[str]
    state: NotRequired[StatePoliciesRequestUpdateLifecyclePolicyOrStr]
    description: NotRequired[str]
    policy_details: NotRequired[PolicyDetailsDict]
    create_interval: NotRequired[int]
    retain_interval: NotRequired[int]
    copy_tags: NotRequired[bool]
    extend_deletion: NotRequired[bool]
    cross_region_copy_targets: NotRequired[list[CrossRegionCopyTargetDict]]
    exclusions: NotRequired[ExclusionsDict]
