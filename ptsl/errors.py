"""
ptsl Exceptions
"""

from typing import Optional, List

from ptsl.PTSL_pb2 import CommandError as CommandErrorResponse
from ptsl.PTSL_pb2 import CommandErrorType


class CommandError(RuntimeError):
    """
    A :class:`Exception` for :class:`CommandError` results
    """
    error_responses: List[CommandErrorResponse]

    def __init__(self, error_responses: List[CommandErrorResponse]) -> None:
        self.error_responses = error_responses
        super().__init__()

    def __str__(self) -> str:
        return super().__str__() + \
            f"ErrType {self.error_type}: {self.error_name} ({self.message})"

    @property
    def is_warning(self) -> bool:
        """
        `True` if command error message is marked as a warning.
        """
        pass

    @property
    def error_type(self) -> CommandErrorType:
        """
        :class:`ptsl.PTSL_pb2.CommandErrorType` enumeration value.
        """
        pass

    @property
    def error_name(self) -> Optional[str]:
        """
        Error name, if available.
        """
        pass

    @property
    def message(self) -> str:
        """
        Error message as returned by the client.
        """
        pass
