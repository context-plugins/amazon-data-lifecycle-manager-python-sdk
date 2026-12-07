from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultPolicy(str, Enum):
    """[Default policies only] Specify the type of default policy to create. To create a default policy for EBS
    snapshots, that creates snapshots of all volumes in the Region that do not have recent backups, specify VOLUME. To
    create a default policy for EBS-backed AMIs, that creates EBS-backed AMIs from all instances in the Region that do
    not have recent backups, specify INSTANCE."""

    VOLUME = "VOLUME"
    INSTANCE = "INSTANCE"

    __str__ = str.__str__


DefaultPolicyOrStr: TypeAlias = Annotated[DefaultPolicy | str, open_enum_validator(DefaultPolicy)]
