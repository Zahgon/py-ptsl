from typing import List
import json

from ptsl import PTSL_pb2 as pt

from ptsl.ops import Operation


class CId_GetTrackList(Operation):

    def __init__(self, **kwargs) -> None:
        self.track_list: List[pt.Track] = []
        super().__init__(**kwargs)

    def json_cleanup(self, in_json: str) -> str:

        pass

    def on_empty_response_body(self):
        pass

    def on_response_body(self, body: pt.GetTrackListResponseBody):
        pass
