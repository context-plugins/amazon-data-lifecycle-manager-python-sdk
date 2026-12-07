from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .retention_archive_tier import RetentionArchiveTier, RetentionArchiveTierDict


class ArchiveRetainRule(SdkBaseModel):
    retention_archive_tier: RetentionArchiveTier = Field(alias="RetentionArchiveTier")


class ArchiveRetainRuleDict(TypedDict):
    retention_archive_tier: RetentionArchiveTierDict
