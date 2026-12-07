from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_unit_retention_archive_tier import IntervalUnitRetentionArchiveTierOrStr


class RetentionArchiveTier(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The maximum number of snapshots to retain in the archive storage tier for each volume. The count must ensure that
    each snapshot remains in the archive tier for at least 90 days. For example, if the schedule creates snapshots every
    30 days, you must specify a count of 3 or more to ensure that each snapshot is archived for at least 90 days."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """Specifies the period of time to retain snapshots in the archive tier. After this period expires, the snapshot is
    permanently deleted."""

    interval_unit: Optional[IntervalUnitRetentionArchiveTierOrStr] = Field(default=UNSET, alias="IntervalUnit")
    """The unit of time in which to measure the Interval. For example, to retain a snapshots in the archive tier for 6
    months, specify Interval=6 and IntervalUnit=MONTHS."""


class RetentionArchiveTierDict(TypedDict):
    count: NotRequired[int]
    interval: NotRequired[int]
    interval_unit: NotRequired[IntervalUnitRetentionArchiveTierOrStr]
