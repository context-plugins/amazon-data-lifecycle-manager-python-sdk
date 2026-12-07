from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_summary import LifecyclePolicySummary, LifecyclePolicySummaryDict


class GetLifecyclePoliciesResponse(SdkBaseModel):
    policies: Optional[list[LifecyclePolicySummary]] = Field(default=UNSET, alias="Policies")
    """Summary information about the lifecycle policies."""


class GetLifecyclePoliciesResponseDict(TypedDict):
    policies: NotRequired[list[LifecyclePolicySummaryDict]]
