from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .archive_retain_rule import ArchiveRetainRule, ArchiveRetainRuleDict


class ArchiveRule(SdkBaseModel):
    retain_rule: ArchiveRetainRule = Field(alias="RetainRule")


class ArchiveRuleDict(TypedDict):
    retain_rule: ArchiveRetainRuleDict
