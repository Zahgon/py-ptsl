from ptsl import ops
from ptsl.PTSL_pb2 import SessionData, AudioData, \
    Session, \
    LinkToSourceAudio, CopyFromSourceAudio, ConsolidateFromSourceAudio, \
    ForceToTargetSessionFormat, \
    LinkToSourceVideo, CopyFromSourceVideo, \
    MT_None, MT_MatchTracks, MT_ImportAsNewTrack, \
    ImportReplaceExistingPlaylists, ImportOverlayNewOnExistingPlaylists, \
    DoNotImport, \
    TrackDataToImport, \
    MaintainAbsoluteTimeCodeValues, MaintainRelativeTimeCodeValues, \
    MapStartTimeCodeTo
# AddAudio, CopyAudio, ConvertAudio, Default, \

# AudioOperations, MediaDestination, MediaLocation


class ImportSessionDataBuilder:

    def __init__(self, engine, session_path: str):
        self._engine = engine
        self._session_path = session_path
        self._import_type = Session  # the only type supported at present
        self._audio_media_option = LinkToSourceAudio
        self._video_media_option = LinkToSourceVideo
        self._handles_ms = 1000

        self._match_track_option = MT_None
        self._playlist_option = DoNotImport
        self._track_data_preset = None
        self._import_clip_gain = False
        self._import_clips_and_media = False
        self._import_volume_automation = False

        self._timecode_mapping_option = MaintainAbsoluteTimeCodeValues
        self._timecode_mapping_start_time = ""
        self._adjust_session_start = False

    def link_to_source_audio(self):
        pass

    def copy_from_source_audio(self):
        pass

    def consolidate_from_source_audio(self, handles_ms: int = 1000):
        pass

    def force_audio_to_session_format(self):
        pass

    def link_to_source_video(self):
        pass

    def copy_from_source_video(self):
        pass

    def match_tracks(self):
        pass

    def import_as_new_tracks(self):
        pass

    def replace_playlists(self):
        pass

    def overlay_playlists(self):
        pass

    def use_track_data_preset(self, preset_path: str):
        pass

    def import_clip_gain(self):
        pass

    def import_clips_and_media(self):
        pass

    def import_volume_automation(self):
        pass

    def maintain_absolute_timecode(self):
        pass

    def maintain_relative_timecode(self):
        pass

    def map_start_timecode(self, to_time: str):
        pass

    def adjust_start_timecode_to_match_source(self):
        pass

    def import_data(self):
        pass
