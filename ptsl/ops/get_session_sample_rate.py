from typing import Optional

from ptsl import PTSL_pb2 as pt

from ptsl.ops import Operation


class CId_GetSessionSampleRate(Operation):

    def sample_rate(self) -> Optional[float]:
        pass
