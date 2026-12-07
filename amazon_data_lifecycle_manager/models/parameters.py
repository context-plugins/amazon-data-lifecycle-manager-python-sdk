from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class Parameters(SdkBaseModel):
    exclude_boot_volume: Optional[bool] = Field(default=UNSET, alias="ExcludeBootVolume")
    """[Custom snapshot policies that target instances only] Indicates whether to exclude the root volume from
    multi-volume snapshot sets. The default is false. If you specify true, then the root volumes attached to targeted
    instances will be excluded from the multi-volume snapshot sets created by the policy."""

    no_reboot: Optional[bool] = Field(default=UNSET, alias="NoReboot")
    """[Custom AMI policies only] Indicates whether targeted instances are rebooted when the lifecycle policy runs. true
    indicates that targeted instances are not rebooted when the policy runs. false indicates that target instances are
    rebooted when the policy runs. The default is true (instances are not rebooted)."""

    exclude_data_volume_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="ExcludeDataVolumeTags")
    """[Custom snapshot policies that target instances only] The tags used to identify data (non-root) volumes to
    exclude from multi-volume snapshot sets. If you create a snapshot lifecycle policy that targets instances and you
    specify tags for this parameter, then data volumes with the specified tags that are attached to targeted instances
    will be excluded from the multi-volume snapshot sets created by the policy."""


class ParametersDict(TypedDict):
    exclude_boot_volume: NotRequired[bool]
    no_reboot: NotRequired[bool]
    exclude_data_volume_tags: NotRequired[list[TagModelDict]]
