from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventParameters(SdkBaseModel):
    event_type: Literal["shareSnapshot"] = Field(default="shareSnapshot", alias="EventType")
    """The type of event. Currently, only snapshot sharing events are supported."""

    snapshot_owner: list[str] = Field(alias="SnapshotOwner")
    """The IDs of the Amazon Web Services accounts that can trigger policy by sharing snapshots with your account. The
    policy only runs if one of the specified Amazon Web Services accounts shares a snapshot with your account."""

    description_regex: str = Field(alias="DescriptionRegex")
    """The snapshot description that can trigger the policy. The description pattern is specified using a regular
    expression. The policy runs only if a snapshot with a description that matches the specified pattern is shared with
    your account. For example, specifying ^.*Created for policy: policy-1234567890abcdef0.*$ configures the policy to
    run only if snapshots created by policy policy-1234567890abcdef0 are shared with your account."""


class EventParametersDict(TypedDict):
    event_type: Literal["shareSnapshot"]
    snapshot_owner: list[str]
    description_regex: str
