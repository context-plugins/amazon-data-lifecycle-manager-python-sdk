from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_region_copy_retain_rule import CrossRegionCopyRetainRule, CrossRegionCopyRetainRuleDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class CrossRegionCopyAction(SdkBaseModel):
    target: str = Field(alias="Target")
    """The target Region."""

    encryption_configuration: EncryptionConfiguration = Field(alias="EncryptionConfiguration")
    retain_rule: Optional[CrossRegionCopyRetainRule] = Field(default=UNSET, alias="RetainRule")


class CrossRegionCopyActionDict(TypedDict):
    target: str
    encryption_configuration: EncryptionConfigurationDict
    retain_rule: NotRequired[CrossRegionCopyRetainRuleDict]
