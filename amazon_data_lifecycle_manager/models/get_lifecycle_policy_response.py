from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy import LifecyclePolicy, LifecyclePolicyDict


class GetLifecyclePolicyResponse(SdkBaseModel):
    policy: Optional[LifecyclePolicy] = Field(default=UNSET, alias="Policy")


class GetLifecyclePolicyResponseDict(TypedDict):
    policy: NotRequired[LifecyclePolicyDict]
