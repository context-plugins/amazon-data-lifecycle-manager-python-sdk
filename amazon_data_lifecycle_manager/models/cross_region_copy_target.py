from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CrossRegionCopyTarget(SdkBaseModel):
    target_region: Optional[str] = Field(default=UNSET, alias="TargetRegion")
    """The target Region, for example us-east-1."""


class CrossRegionCopyTargetDict(TypedDict):
    target_region: NotRequired[str]
