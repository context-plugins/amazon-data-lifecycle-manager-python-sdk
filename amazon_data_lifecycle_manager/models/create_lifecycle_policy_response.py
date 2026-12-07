from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLifecyclePolicyResponse(SdkBaseModel):
    policy_id: Optional[str] = Field(default=UNSET, alias="PolicyId")
    """The identifier of the lifecycle policy."""


class CreateLifecyclePolicyResponseDict(TypedDict):
    policy_id: NotRequired[str]
