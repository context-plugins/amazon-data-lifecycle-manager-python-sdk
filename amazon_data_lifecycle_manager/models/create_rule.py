from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit_create_rule import IntervalUnitCreateRuleOrStr
from .enums.location import LocationOrStr
from .script import Script, ScriptDict


class CreateRule(SdkBaseModel):
    location: Optional[LocationOrStr] = Field(default=UNSET, alias="Location")
    """[Custom snapshot policies only] Specifies the destination for snapshots created by the policy. The allowed
    destinations depend on the location of the targeted resources. If the policy targets resources in a Region, then you
    must create snapshots in the same Region as the source resource. If the policy targets resources in a Local Zone,
    you can create snapshots in the same Local Zone or in its parent Region. If the policy targets resources on an
    Outpost, then you can create snapshots on the same Outpost or in its parent Region. Specify one of the following
    values: To create snapshots in the sam"""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The interval between snapshots. The supported values are 1, 2, 3, 4, 6, 8, 12, and 24."""

    interval_unit: Optional[IntervalUnitCreateRuleOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The interval unit."""

    times: Optional[list[str]] = Field(default=UNSET, alias="Times")
    """The time, in UTC, to start the operation. The supported format is hh:mm. The operation occurs within a one-hour
    window following the specified time. If you do not specify a time, Amazon Data Lifecycle Manager selects a time
    within the next 24 hours."""

    cron_expression: Optional[str] = Field(default=UNSET, alias="CronExpression")
    """The schedule, as a Cron expression. The schedule interval must be between 1 hour and 1 year. For more
    information, see the Cron expressions reference in the Amazon EventBridge User Guide."""

    scripts: Optional[list[Script]] = Field(default=UNSET, alias="Scripts")
    """[Custom snapshot policies that target instances only] Specifies pre and/or post scripts for a snapshot lifecycle
    policy that targets instances. This is useful for creating application-consistent snapshots, or for performing
    specific administrative tasks before or after Amazon Data Lifecycle Manager initiates snapshot creation. For more
    information, see Automating application-consistent snapshots with pre and post scripts."""


class CreateRuleDict(TypedDict):
    location: NotRequired[LocationOrStr]
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitCreateRuleOrStr]
    times: NotRequired[list[str]]
    cron_expression: NotRequired[str]
    scripts: NotRequired[list[ScriptDict]]
