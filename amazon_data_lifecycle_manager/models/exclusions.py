from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class Exclusions(SdkBaseModel):
    exclude_boot_volumes: Optional[bool] = Field(default=UNSET, alias="ExcludeBootVolumes")
    """[Default policies for EBS snapshots only] Indicates whether to exclude volumes that are attached to instances as
    the boot volume. If you exclude boot volumes, only volumes attached as data (non-boot) volumes will be backed up by
    the policy. To exclude boot volumes, specify true."""

    exclude_volume_types: Optional[list[str]] = Field(default=UNSET, alias="ExcludeVolumeTypes")
    """[Default policies for EBS snapshots only] Specifies the volume types to exclude. Volumes of the specified types
    will not be targeted by the policy."""

    exclude_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="ExcludeTags")
    """[Default policies for EBS-backed AMIs only] Specifies whether to exclude volumes that have specific tags."""


class ExclusionsDict(TypedDict):
    exclude_boot_volumes: NotRequired[bool]
    exclude_volume_types: NotRequired[list[str]]
    exclude_tags: NotRequired[list[TagModelDict]]
