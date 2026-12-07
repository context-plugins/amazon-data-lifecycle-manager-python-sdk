from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_region_copy_deprecate_rule import CrossRegionCopyDeprecateRule, CrossRegionCopyDeprecateRuleDict
from .cross_region_copy_retain_rule import CrossRegionCopyRetainRule, CrossRegionCopyRetainRuleDict


class CrossRegionCopyRule(SdkBaseModel):
    target_region: Optional[str] = Field(default=UNSET, alias="TargetRegion")
    """Use this parameter for AMI policies only. For snapshot policies, use Target instead. For snapshot policies
    created before the Target parameter was introduced, this parameter indicates the target Region for snapshot copies.
    [Custom AMI policies only] The target Region or the Amazon Resource Name (ARN) of the target Outpost for the
    snapshot copies."""

    target: Optional[str] = Field(default=UNSET, alias="Target")
    """Use this parameter for snapshot policies only. For AMI policies, use TargetRegion instead. [Custom snapshot
    policies only] The target Region or the Amazon Resource Name (ARN) of the target Outpost for the snapshot copies."""

    encrypted: bool = Field(alias="Encrypted")
    """To encrypt a copy of an unencrypted snapshot if encryption by default is not enabled, enable encryption using
    this parameter. Copies of encrypted snapshots are encrypted, even if this parameter is false or if encryption by
    default is not enabled."""

    cmk_arn: Optional[str] = Field(default=UNSET, alias="CmkArn")
    """The Amazon Resource Name (ARN) of the KMS key to use for EBS encryption. If this parameter is not specified, the
    default KMS key for the account is used."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="CopyTags")
    """Indicates whether to copy all user-defined tags from the source snapshot or AMI to the cross-Region copy."""

    retain_rule: Optional[CrossRegionCopyRetainRule] = Field(default=UNSET, alias="RetainRule")
    deprecate_rule: Optional[CrossRegionCopyDeprecateRule] = Field(default=UNSET, alias="DeprecateRule")


class CrossRegionCopyRuleDict(TypedDict):
    target_region: NotRequired[str]
    target: NotRequired[str]
    encrypted: bool
    cmk_arn: NotRequired[str]
    copy_tags: NotRequired[bool]
    retain_rule: NotRequired[CrossRegionCopyRetainRuleDict]
    deprecate_rule: NotRequired[CrossRegionCopyDeprecateRuleDict]
