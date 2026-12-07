from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionHandlerService(str, Enum):
    """Indicates the service used to execute the pre and/or post scripts. If you are using custom SSM documents or
    automating application-consistent snapshots of SAP HANA workloads, specify AWS_SYSTEMS_MANAGER. If you are
    automating VSS Backups, omit this parameter. Default: AWS_SYSTEMS_MANAGER"""

    AWS_SYSTEMS_MANAGER = "AWS_SYSTEMS_MANAGER"

    __str__ = str.__str__


ExecutionHandlerServiceOrStr: TypeAlias = Annotated[
    ExecutionHandlerService | str, open_enum_validator(ExecutionHandlerService)
]
