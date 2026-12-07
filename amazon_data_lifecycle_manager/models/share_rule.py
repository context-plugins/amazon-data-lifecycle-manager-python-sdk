from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unshare_interval_unit import UnshareIntervalUnitOrStr


class ShareRule(SdkBaseModel):
    target_accounts: list[str] = Field(alias="TargetAccounts")
    """The IDs of the Amazon Web Services accounts with which to share the snapshots."""

    unshare_interval: Optional[int] = Field(default=UNSET, alias="UnshareInterval")
    """The period after which snapshots that are shared with other Amazon Web Services accounts are automatically
    unshared."""

    unshare_interval_unit: Optional[UnshareIntervalUnitOrStr] = Field(default=UNSET, alias="UnshareIntervalUnit")
    """The unit of time for the automatic unsharing interval."""


class ShareRuleDict(TypedDict):
    target_accounts: list[str]
    unshare_interval: NotRequired[int]
    unshare_interval_unit: NotRequired[UnshareIntervalUnitOrStr]
