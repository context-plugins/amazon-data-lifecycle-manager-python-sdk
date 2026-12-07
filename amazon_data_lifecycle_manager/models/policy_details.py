from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .cross_region_copy_target import CrossRegionCopyTarget, CrossRegionCopyTargetDict
from .enums.policy_language import PolicyLanguageOrStr
from .enums.policy_type_policy_details import PolicyTypePolicyDetailsOrStr
from .enums.resource_location import ResourceLocationOrStr
from .enums.resource_type import ResourceTypeOrStr
from .enums.resource_type_policy_details import ResourceTypePolicyDetailsOrStr
from .event_source import EventSource, EventSourceDict
from .exclusions import Exclusions, ExclusionsDict
from .parameters import Parameters, ParametersDict
from .schedule import Schedule, ScheduleDict
from .tag_model import TagModel, TagModelDict


class PolicyDetails(SdkBaseModel):
    policy_type: Optional[PolicyTypePolicyDetailsOrStr] = Field(default=UNSET, alias="PolicyType")
    """The type of policy. Specify EBS_SNAPSHOT_MANAGEMENT to create a lifecycle policy that manages the lifecycle of
    Amazon EBS snapshots. Specify IMAGE_MANAGEMENT to create a lifecycle policy that manages the lifecycle of EBS-backed
    AMIs. Specify EVENT_BASED_POLICY to create an event-based policy that performs specific actions when a defined event
    occurs in your Amazon Web Services account. The default is EBS_SNAPSHOT_MANAGEMENT."""

    resource_types: Optional[list[ResourceTypeOrStr]] = Field(default=UNSET, alias="ResourceTypes")
    """[Custom snapshot policies only] The target resource type for snapshot and AMI lifecycle policies. Use VOLUME to
    create snapshots of individual volumes or use INSTANCE to create multi-volume snapshots from the volumes for an
    instance."""

    resource_locations: Optional[list[ResourceLocationOrStr]] = Field(default=UNSET, alias="ResourceLocations")
    """[Custom snapshot and AMI policies only] The location of the resources to backup. If the source resources are
    located in a Region, specify CLOUD. In this case, the policy targets all resources of the specified type with
    matching target tags across all Availability Zones in the Region. [Custom snapshot policies only] If the source
    resources are located in a Local Zone, specify LOCAL_ZONE. In this case, the policy targets all resources of the
    specified type with matching target tags across all Local Zones in the Region. If the source resources are located
    on an Outpost in your account, specify OU"""

    target_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="TargetTags")
    """[Custom snapshot and AMI policies only] The single tag that identifies targeted resources for this policy."""

    schedules: Optional[list[Schedule]] = Field(default=UNSET, alias="Schedules")
    """[Custom snapshot and AMI policies only] The schedules of policy-defined actions for snapshot and AMI lifecycle
    policies. A policy can have up to four schedules—one mandatory schedule and up to three optional schedules."""

    parameters: Optional[Parameters] = Field(default=UNSET, alias="Parameters")
    event_source: Optional[EventSource] = Field(default=UNSET, alias="EventSource")
    actions: Optional[list[Action]] = Field(default=UNSET, alias="Actions")
    """[Event-based policies only] The actions to be performed when the event-based policy is activated. You can specify
    only one action per policy."""

    policy_language: Optional[PolicyLanguageOrStr] = Field(default=UNSET, alias="PolicyLanguage")
    """The type of policy to create. Specify one of the following: SIMPLIFIED To create a default policy. STANDARD To
    create a custom policy."""

    resource_type: Optional[ResourceTypePolicyDetailsOrStr] = Field(default=UNSET, alias="ResourceType")
    """[Default policies only] Specify the type of default policy to create. To create a default policy for EBS
    snapshots, that creates snapshots of all volumes in the Region that do not have recent backups, specify VOLUME. To
    create a default policy for EBS-backed AMIs, that creates EBS-backed AMIs from all instances in the Region that do
    not have recent backups, specify INSTANCE."""

    create_interval: Optional[int] = Field(default=UNSET, alias="CreateInterval")
    """[Default policies only] Specifies how often the policy should run and create snapshots or AMIs. The creation
    frequency can range from 1 to 7 days. If you do not specify a value, the default is 1. Default: 1"""

    retain_interval: Optional[int] = Field(default=UNSET, alias="RetainInterval")
    """[Default policies only] Specifies how long the policy should retain snapshots or AMIs before deleting them. The
    retention period can range from 2 to 14 days, but it must be greater than the creation frequency to ensure that the
    policy retains at least 1 snapshot or AMI at any given time. If you do not specify a value, the default is 7.
    Default: 7"""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="CopyTags")
    """[Default policies only] Indicates whether the policy should copy tags from the source resource to the snapshot or
    AMI. If you do not specify a value, the default is false. Default: false"""

    cross_region_copy_targets: Optional[list[CrossRegionCopyTarget]] = Field(
        default=UNSET, alias="CrossRegionCopyTargets"
    )
    """[Default policies only] Specifies destination Regions for snapshot or AMI copies. You can specify up to 3
    destination Regions. If you do not want to create cross-Region copies, omit this parameter."""

    extend_deletion: Optional[bool] = Field(default=UNSET, alias="ExtendDeletion")
    """[Default policies only] Defines the snapshot or AMI retention behavior for the policy if the source volume or
    instance is deleted, or if the policy enters the error, disabled, or deleted state. By default
    (ExtendDeletion=false): If a source resource is deleted, Amazon Data Lifecycle Manager will continue to delete
    previously created snapshots or AMIs, up to but not including the last one, based on the specified retention period.
    If you want Amazon Data Lifecycle Manager to delete all snapshots or AMIs, including the last one, specify true. If
    a policy enters the error, disabled, or deleted sta"""

    exclusions: Optional[Exclusions] = Field(default=UNSET, alias="Exclusions")


class PolicyDetailsDict(TypedDict):
    policy_type: NotRequired[PolicyTypePolicyDetailsOrStr]
    resource_types: NotRequired[list[ResourceTypeOrStr]]
    resource_locations: NotRequired[list[ResourceLocationOrStr]]
    target_tags: NotRequired[list[TagModelDict]]
    schedules: NotRequired[list[ScheduleDict]]
    parameters: NotRequired[ParametersDict]
    event_source: NotRequired[EventSourceDict]
    actions: NotRequired[list[ActionDict]]
    policy_language: NotRequired[PolicyLanguageOrStr]
    resource_type: NotRequired[ResourceTypePolicyDetailsOrStr]
    create_interval: NotRequired[int]
    retain_interval: NotRequired[int]
    copy_tags: NotRequired[bool]
    cross_region_copy_targets: NotRequired[list[CrossRegionCopyTargetDict]]
    extend_deletion: NotRequired[bool]
    exclusions: NotRequired[ExclusionsDict]
