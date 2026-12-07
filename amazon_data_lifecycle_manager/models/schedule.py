from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .archive_rule import ArchiveRule, ArchiveRuleDict
from .create_rule import CreateRule, CreateRuleDict
from .cross_region_copy_rule import CrossRegionCopyRule, CrossRegionCopyRuleDict
from .deprecate_rule import DeprecateRule, DeprecateRuleDict
from .fast_restore_rule import FastRestoreRule, FastRestoreRuleDict
from .retain_rule import RetainRule, RetainRuleDict
from .share_rule import ShareRule, ShareRuleDict
from .tag_model import TagModel, TagModelDict


class Schedule(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the schedule."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="CopyTags")
    """Copy all user-defined tags on a source volume to snapshots of the volume created by this policy."""

    tags_to_add: Optional[list[TagModel]] = Field(default=UNSET, alias="TagsToAdd")
    """The tags to apply to policy-created resources. These user-defined tags are in addition to the Amazon Web
    Services-added lifecycle tags."""

    variable_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="VariableTags")
    """[AMI policies and snapshot policies that target instances only] A collection of key/value pairs with values
    determined dynamically when the policy is executed. Keys may be any valid Amazon EC2 tag key. Values must be in one
    of the two following formats: $(instance-id) or $(timestamp). Variable tags are only valid for EBS Snapshot
    Management – Instance policies."""

    create_rule: Optional[CreateRule] = Field(default=UNSET, alias="CreateRule")
    retain_rule: Optional[RetainRule] = Field(default=UNSET, alias="RetainRule")
    fast_restore_rule: Optional[FastRestoreRule] = Field(default=UNSET, alias="FastRestoreRule")
    cross_region_copy_rules: Optional[list[CrossRegionCopyRule]] = Field(default=UNSET, alias="CrossRegionCopyRules")
    """Specifies a rule for copying snapshots or AMIs across Regions. You can't specify cross-Region copy rules for
    policies that create snapshots on an Outpost or in a Local Zone. If the policy creates snapshots in a Region, then
    snapshots can be copied to up to three Regions or Outposts."""

    share_rules: Optional[list[ShareRule]] = Field(default=UNSET, alias="ShareRules")
    """[Custom snapshot policies only] The rule for sharing snapshots with other Amazon Web Services accounts."""

    deprecate_rule: Optional[DeprecateRule] = Field(default=UNSET, alias="DeprecateRule")
    archive_rule: Optional[ArchiveRule] = Field(default=UNSET, alias="ArchiveRule")


class ScheduleDict(TypedDict):
    name: NotRequired[str]
    copy_tags: NotRequired[bool]
    tags_to_add: NotRequired[list[TagModelDict]]
    variable_tags: NotRequired[list[TagModelDict]]
    create_rule: NotRequired[CreateRuleDict]
    retain_rule: NotRequired[RetainRuleDict]
    fast_restore_rule: NotRequired[FastRestoreRuleDict]
    cross_region_copy_rules: NotRequired[list[CrossRegionCopyRuleDict]]
    share_rules: NotRequired[list[ShareRuleDict]]
    deprecate_rule: NotRequired[DeprecateRuleDict]
    archive_rule: NotRequired[ArchiveRuleDict]
