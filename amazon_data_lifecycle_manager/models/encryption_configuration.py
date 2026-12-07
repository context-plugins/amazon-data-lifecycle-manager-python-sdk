from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EncryptionConfiguration(SdkBaseModel):
    encrypted: bool = Field(alias="Encrypted")
    """To encrypt a copy of an unencrypted snapshot when encryption by default is not enabled, enable encryption using
    this parameter. Copies of encrypted snapshots are encrypted, even if this parameter is false or when encryption by
    default is not enabled."""

    cmk_arn: Optional[str] = Field(default=UNSET, alias="CmkArn")
    """The Amazon Resource Name (ARN) of the KMS key to use for EBS encryption. If this parameter is not specified, the
    default KMS key for the account is used."""


class EncryptionConfigurationDict(TypedDict):
    encrypted: bool
    cmk_arn: NotRequired[str]
