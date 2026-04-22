from ptsl.PTSL_pb2 import DontShowCrossfades, ShowCrossfades, \
    CombineCrossfadedClips, BarsBeats, MinSecs, TimeCode, \
    FeetFrames, Samples, UTF8, TextEdit, ESI_String, ESI_File, \
    AllTracks, SelectedTracksOnly

import ptsl
from ptsl import ops


class ExportSessionTextBuilder:

    def __init__(self, engine: 'ptsl.Engine'):
        self._engine = engine
        self._include_clip_list = False
        self._include_file_list = False
        self._include_markers = False
        self._include_plugin_list = False
        self._include_track_edls = False
        self._show_sub_frames = False
        self._track_list_type = None
        self._include_user_timestamps = False
        self._fade_handling_type = DontShowCrossfades
        self._track_offset_options = TimeCode
        self._encoding = UTF8
        self._output_type = ESI_String
        self._output_path = None

    def include_clip_list(self):
        pass

    def include_file_list(self):
        pass

    def include_markers(self):
        pass

    def include_plugin_list(self):
        pass

    def include_track_edls(self):
        pass

    def show_sub_frames(self):
        pass

    def all_tracks(self):
        pass

    def selected_tracks_only(self):
        pass

    def dont_show_crossfades(self):
        pass

    def show_crossfades(self):
        pass

    def combine_crossfaded_clips(self):
        pass

    def time_type(self, value: str):
        """
        Set the time type.

        :param value: A string indicating the time format. Can
            be "tc", "timecode", "bars+beats", "min:sec",
            "feet+frames". Any otrher value will set the time
            type to Samples.
        """
        pass

    def utf8_encoding(self):
        pass

    def textedit_encoding(self):
        pass

    def export_file(self, path: str) -> None:
        pass

    def export_string(self) -> str:
        pass
