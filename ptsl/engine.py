"""
ptsl Engine - Engine class and context manager
"""

from __future__ import annotations
from typing import Optional, Tuple, List

from contextlib import contextmanager

import ptsl
from ptsl import ops
from ptsl.builders.create_session_builder import \
    CreateSessionBuilder, CreateSessionFromTemplateBuilder, \
    CreateSessionFromAAFBuilder
from ptsl.builders.export_text_builder import \
    ExportSessionTextBuilder
from ptsl.builders.import_builder import \
    ImportSessionDataBuilder

import ptsl.PTSL_pb2 as pt
from ptsl.PTSL_pb2 import SessionAudioFormat, BitDepth, FileLocation, \
    EM_FileType, EM_SourceInfo, EM_AudioInfo, EM_VideoInfo, \
    EM_LocationInfo, EM_DolbyAtmosInfo, TripleBool, SessionTimeCodeRate, \
    SessionFeetFramesRate, SessionRatePull, Track, \
    PlaybackMode, RecordMode, AutomationDataOptions, \
    PasteSpecialOptions, TrackOffsetOptions, TrackListInvertibleFilter, \
    ExportFileType, ResolveDuplicateNamesBy, ExportFormat, \
    MemoryLocationReference, MemoryLocationProperties, \
    TimeProperties, ClipLocation, \
    TrackFormat, TrackType, TrackTimebase, \
    AudioOperations, MediaDestination, MediaLocation, \
    SpotLocationType, Start, TimeCode, \
    TimelineUpdateVideo, SelectionMode, \
    TimelineLocationType, TLType_TimeCode, \
    EditMode, EditTool


@contextmanager
def open_engine(*args, **kwargs):
    """
    Open a ptsl engine. Engine will close with the context.
    :param company_name: The company name to register.
    :param application_name: The application name to register.
    :param certificate_path: A path to a certificate (deprecated).
    """
    engine = Engine(*args, **kwargs)

    try:
        yield engine
    finally:
        engine.close()


class Engine:
    """
    A callable interface for PTSL.

    The Engine exposes PTSL commands as methods, translating call
    arguments into corresponding requests, and then translating
    responses into return objects. So, instead of creating a request,
    dispatching a command to the client with the request object,
    receving a response (or error) and processing it, you can simply
    call a method on the Engine with parameters, and that method returns
    a value.

    One of the goals of the engine class is to hide as many redundant
    value classes from the PTSL protocol as possible, so where the PTSL
    client may return an enumeration value for the session sample rate,
    the Engine returns a simple integer. Entity types, like :class:`Track`
    or :class:`MemoryLocation` objects are retained.

    The `Engine` initializes a new :class:`Client` object by passing its
    initialization parameters to :meth:`~ptsl.Client.__init__`
    """

    client: ptsl.Client

    def __init__(self,
                 company_name: Optional[str] = None,
                 application_name: Optional[str] = None,
                 certificate_path: Optional[str] = None,
                 address='localhost:31416'):

        self.client = ptsl.Client(certificate_path=certificate_path,
                                  company_name=company_name,
                                  application_name=application_name,
                                  address=address)

    def close(self):
        """
        Close the engine.
        """
        self.client.close()

    def ptsl_version(self) -> int:
        """
        Requests the current PTSL version running on the server and returns the
        reponse value.

        :returns: The server's PTSL version number.
        :rtype: int
        """
        pass

    def host_ready_check(self):
        """
        Runs the `HostReadyCheck` message on the host, any error
        is returned as an exception.

        .. note:: This method will succeed even if the client
            connection is not registered.
        """
        pass

    def create_session(self,
                       name: str,
                       path: str) -> CreateSessionBuilder:
        """
        Create a new Pro Tools session. Returns a
        :class:`~ptsl.builders.create_session_builder.CreateSessionBuilder`
        object used to customize the creation request.

        .. sourcecode:: python
           :caption: Creating a session with a builder

           b = engine.create_session("My Session", "/Path/to/Session")
           b.wave_format()
           b.sample_rate(96000)
           b.bit_depth(32)
           b.create() # Session is created

        :param str name: Session Name
        :param str path: Path to the new session
        """
        pass

    def create_session_from_template(
            self,
            template_group: str,
            template_name: str,
            name: str,
            path: str) -> CreateSessionFromTemplateBuilder:
        """
        Create a new session with an installed template.

        :param str template_group: Name of the template group
        :param str template_name: Name of the template to use
        :param str name: Name of the new session
        :param str path: Path for the new session
        """
        pass

    def create_session_from_aaf(
            self,
            name: str,
            path: str,
            aaf_path: str) -> CreateSessionFromAAFBuilder:
        """
        Create a session from an AAF.

        :param str name: Name of the new session
        :param str path: Path for the new session
        :param str aaf_path: Path to the AAF file to convert
        """
        pass

    def open_session(self, path: str):
        """
        Open a session.
        """
        pass

    def close_session(self, save_on_close: bool):
        """
        Close the currently-open session.
        """
        pass

    def save_session(self):
        """
        Save the currently-open session.
        """
        pass

    def save_session_as(self, path: str, name: str):
        """
        Save the currently-open session as a new name to a different path.

        :param str path: Path to the new session
        :param str name: New name for the session
        """
        pass

    def export_session_as_text(self) -> ExportSessionTextBuilder:
        """
        Export the open session as text.
        """
        pass

    def import_data(self,
                    session_path: str
                    ) -> ImportSessionDataBuilder:
        """
        Import session data into the currently-open session.
        """
        pass

    def import_audio(self,
                     file_list: List[str],
                     destination_path: Optional[str] = None,
                     audio_operations: Optional[AudioOperations] = None,
                     audio_destination: Optional[MediaDestination] = None,
                     audio_location: Optional[MediaLocation] = None,
                     timecode: Optional[str] = None,
                     location_type: Optional[SpotLocationType] = Start,
                     location_options: Optional[TrackOffsetOptions] = TimeCode
                     ) -> None:
        """
        Import audio data into the currently-open session.
        location_data needs to be provided regardless if empty.
        Just a basic implementation for audio data import TC based only.
        """
        pass

    def select_all_clips_on_track(self, track_name: str):
        """
        Select all clips on track.

        :param str track_name: Name of the track to select all clips on.
        """
        pass

    def extend_selection_to_target_tracks(self, tracks: List[str]):
        """
        Extend selection to target tracks.

        :param List[str] tracks: A list of track names to extend
            the selection to.
        """
        pass

    def trim_to_selection(self):
        """
        Trim selected clips to the edit selection range.
        """
        pass

    def create_batch_fades(self, preset_name: str, adjust_bounds: bool):
        """
        Create batch fades for the timeline selection based on a preset.

        :param str preset_name: Name of the batch fades preset to use.
        :param bool adjust_bounds: Auto-adjust clip boundaries to accomodate
            fades.
        """
        pass

    def rename_target_track(self, old_name: str, new_name: str):
        """
        Renames a track in the currently-open session.

        :param str old_name: The name of the track to rename.
        :param str new_name: The new name to give the track.
        """
        pass

    def rename_selected_clip(
            self,
            new_name: str,
            rename_file: bool = True,
            clip_location: 'ClipLocation' = pt.CL_Timeline):
        """
        Renames a clip in the current session.

        :param str new_name: New name for the clip
        :param bool rename_file: If true, file will be renamed as well
        :param CL_ClipLocation clip_location: Clip selection location,
            defaults to :attr:`~ptsl.PTSL_pb2.CL_ClipLocation.CL_Timeline`
        """
        pass

    def rename_target_clip(self, clip_name: str,
                           new_name: str,
                           rename_file: bool = True):
        """
        Renames a named clip in the current session.
        """
        pass

    def toggle_play_state(self):
        """
        Toggle the play state.
        """
        pass

    def toggle_record_enable(self):
        """
        Toggle record enable.
        """
        pass

    def play_half_speed(self):
        """
        Play at half speed.
        """
        pass

    def record_half_speed(self):
        """
        Record at half speed.
        """
        pass

    def create_memory_location(
            self,
            start_time: Optional[str] = None,
            memory_number: Optional[int] = None,
            name: Optional[str] = None,
            end_time: Optional[str] = None,
            location: Optional[str] = None,
            track_name: Optional[str] = None,
            time_properties:
            Optional[TimeProperties] = None,
            reference: Optional[MemoryLocationReference] = None,
            general_properties: Optional[MemoryLocationProperties] = None,
            comments: Optional[str] = None,
            color_index: Optional[int] = None
    ) -> None:
        """
        Create a new memory location.
        """
        pass

    def edit_memory_location(self, location_number: int,
                             name: str,
                             start_time: str, end_time: str,
                             time_properties: 'TimeProperties',
                             reference: 'MemoryLocationReference',
                             general_properties: 'MemoryLocationProperties',
                             comments: str):
        """
        Edit a memory location.

        :param int location_number: Location number to edit (if location
            does not exist, this will create a new location in 2023.6)
        :param str name: Location name
        :param str start_time: Start time
        :param str end_time: End time
        :param TimeProperties time_properties: Time properties, either this
            is a range or a marker
        :param MemoryLocationReference reference: Reference
        :param MemoryLocationProperties general_properties: Location properties
        :param str comments: Comment field
        """
        pass

    def get_memory_locations(self) -> List[pt.MemoryLocation]:
        """
        Get a list of all memory locations in currently-open session.
        """
        pass

    def consolidate_clip(self):
        """
        Consolidate time selection.
        """
        pass

    def export_clips_as_files(
            self,
            path: str,
            ftype: 'ExportFileType', bit_depth: 'BitDepth',
            ex_format: Optional['ExportFormat'] = None,
            enforce_avid_compatibility: bool = False,
            resolve_duplicates: Optional['ResolveDuplicateNamesBy'] = None
    ):
        """
        Export clips as files.

        :param path: Export directory path. (A MacOS path to a folder, must
            end with a colon ":".)
        :param ftype: File type, WAV/AIFF/etc.
        :param bit_depth: Bit Depth
        :param ex_format: Export file format, mono/multiple mono/interleaved
        :param enforce_avid_compatibilty: Enforce Avid compatibility
        :param resolve_duplicates: Duplicate name resolution method
        :raises: :class:`~ptls.errors.CommandError` A :attr:`PT_UnknownError`
            if the ``path`` argument does not end with a colon.
        """
        pass

    def get_file_location(
            self,
            filters=None) -> List['FileLocation']:
        """
        Get a list of file locations meeting a set of criteria.

        :param filters: a List of
            :py:class:`~ptsl.PTSL_pb2.FileLocationTypeFilter`
            If none, defaults
            to [:attr:`~ptsl.PTSL_pb2.FileLocationTypeFilter.All_Files`]
        :returns: a List of :py:class:`~ptsl.PTSL_pb2.FileLocation`
        """
        pass

    def export_mix(
            self,
            base_name: str,
            file_type: 'EM_FileType',
            sources: List['EM_SourceInfo'],
            audio_info: 'EM_AudioInfo',
            video_info: 'EM_VideoInfo',
            location_info: 'EM_LocationInfo',
            dolby_atmos_info: 'EM_DolbyAtmosInfo',
            offline_bounce: 'TripleBool'
    ):
        """
        Export mixes/"Bounce to Disk" busses in the currently-open session.

        .. note:: This method runs synchronously and will not return until the
                bounce has completed.

        :param EM_FileType file_type: Export file type
        :param List[EM_SourceInfo] sources: Busses to bounce
        :param EM_AudioInfo audio_info: Audio options
        :param EM_VideoInfo video_info: Video options
        :param EM_LocationInfo location_info: Output folder settings
        :param EM_DolbyAtmosInfo dolby_atmos_info: Dolby Atmos output settings
        :param bool offline_bounce: Bounce offline option
        """
        pass

    def session_name(self) -> str:
        """
        Name of the current open session.
        """
        pass

    def session_path(self) -> str:
        """
        Path to the current open session.
        """
        pass

    def session_sample_rate(self) -> Optional[int]:
        """
        Open session sample rate.
        """
        pass

    def session_audio_format(self) -> 'SessionAudioFormat':
        """
        Open session audio format.
        """
        pass

    def session_bit_depth(self) -> 'BitDepth':
        pass

    def session_interleaved_state(self) -> bool:
        """
        Session audio file interleaved state.
        """
        pass

    def session_timecode_rate(self) -> 'SessionTimeCodeRate':
        """
        Session timecode rate.
        """
        pass

    def session_start_time(self) -> str:
        """
        Session start time.
        """
        pass

    def session_length(self) -> str:
        """
        Session length.

        :returns: Session length, as a string in the current
            time code format.
        """
        pass

    def session_feet_frames_rate(self) -> 'SessionFeetFramesRate':
        """
        Session feet-frames rate.
        """
        pass

    def session_audio_rate_pull(self) -> 'SessionRatePull':
        """
        Audio pull setting of the currently-open session.
        """
        pass

    def session_video_rate_pull(self) -> 'SessionRatePull':
        """
        Video pull setting of the currently-open session.
        """
        pass

    def transport_state(self) -> str:
        """
        Current transport state.
        """
        pass

    def transport_armed(self) -> bool:
        """
        Transport record-arm state.
        """
        pass

    def playback_modes(self) -> Tuple[bool, bool, bool]:
        """
        Transport's current set of playback modes.

        :returns: A Tuple of (`is_normal`, `is_loop`, `is_dynamic_transport`)
        """
        pass

    def record_mode(self) -> 'RecordMode':
        """
        Transport's current record mode.
        """
        pass

    def track_list(
            self,
            filters: List['TrackListInvertibleFilter'] = []
    ) -> List['Track']:
        """
        Get a list of the tracks in the current session.

        :param filters: Track list filters. Defaults to
            [:attr:`ptsl.PTSL_pb2.TrackListFilter.All`]
        """
        pass

    def set_playback_mode(self, new_mode: 'PlaybackMode'):
        """
        Set the playback mode.
        """
        pass

    def set_record_mode(
            self,
            new_mode: 'RecordMode',
            record_arm_transport: bool):
        """
        Set the record mode.
        """
        pass

    def set_session_bit_depth(self, new_bit_depth: 'BitDepth'):
        """
        Set session bit depth.
        """
        pass

    def set_session_audio_format(self, new_audio_format: 'SessionAudioFormat'):
        """
        Set session audio format.
        """
        pass

    def set_session_start_time(
            self,
            new_start: str,
            track_offset_opts: 'TrackOffsetOptions',
            maintain_relative: bool
    ):
        """
        Set session start time.

        :param new_start: New timecode start time
        :param track_offset_opts: The time format of ``new_start``.
        :param maintain_relative: If `True`, clips will retain their time
            position relative to the beginning of the session.
        """
        pass

    def set_session_length(self, new_length: str):
        """
        Set the session length as a timecode value string.

        .. important:: The ``new_length`` value must be greater
            than "06:00:00:00", the PTSL server will reject the
            change and return an error otherwise.
        """
        pass

    def set_session_interleaved_state(self, new_state: bool):
        """
        Set session interleaved state.
        """
        pass

    def set_session_time_code_rate(self, tc_rate: 'SessionTimeCodeRate'):
        """
        Set session timecode rate.
        """
        pass

    def set_session_feet_frames_rate(self, ff_rate: 'SessionFeetFramesRate'):
        """
        Set session feet+frames rate.
        """
        pass

    def set_session_audio_rate_pull(self, pull_rate: 'SessionRatePull'):
        """
        Set session audio rate pull.
        """
        pass

    def set_session_video_rate_pull(self, pull_rate: 'SessionRatePull'):
        """
        Set session video rate pull.
        """
        pass

    def cut(self, special: Optional['AutomationDataOptions'] = None):
        """
        Execute an Edit > Cut.
        """
        pass

    def copy(self, special: Optional['AutomationDataOptions'] = None):
        """
        Execute an Edit > Copy.
        """
        pass

    def paste(self, special: Optional['PasteSpecialOptions'] = None):
        """
        Execute an Edit > Paste.
        """
        pass

    def clear(self, special: Optional['AutomationDataOptions'] = None):
        """
        Execute an Edit > Clear.
        """
        pass

    def refresh_target_audio_files(self, files: List[str]):
        """
        Refresh target audio files.

        :param files: A list of files to refresh.
        """
        pass

    def refresh_all_modified_audio_files(self):
        """
        Refreshes all modified audio files.
        """
        pass

    # PT 2023.9
    # TODO add GetEditModeOptions, SetEditModeOptions

    def create_new_tracks(self,
                          number_of_tracks: Optional[int] = None,
                          track_name: Optional[str] = None,
                          track_format: Optional[TrackFormat] = None,
                          track_type: Optional[TrackType] = None,
                          track_timebase: Optional[TrackTimebase] = None
                          ):
        """
        Create new Tracks
        """
        pass

    def select_tracks_by_name(self, names: List[str],
                              mode: Optional['SelectionMode'] = pt.SM_Replace):
        """
        Selects all tracks matching any of the passed names literally.
        """
        pass

    def get_edit_mode(self) -> dict[str, EditMode | list[EditMode]]:
        """
        Gets the current session edit mode as well as all possible options

        :returns: A dictionary containing the current edit mode
        and all possible edit modes
        """
        pass

    def set_edit_mode(self, mode: EditMode) -> None:
        """
        Sets the current session edit mode
        """
        pass

    def get_edit_tool(self) -> dict[str, EditTool | list[EditTool]]:
        """
        Gets the current session edit tool as well as all possible options

        :returns: A dictionary containing the current edit tool
        and all possible edit tools
        """
        pass

    def set_edit_tool(self, tool: EditTool) -> None:
        """
        Sets the current session edit tool
        """
        pass

    def recall_zoom_preset(self, preset: int) -> None:
        """
        Recall a zoom preset in Pro Tools.
        """
        pass

    def get_timeline_selection(self,
                               format: TimelineLocationType = TLType_TimeCode
                               ) -> Tuple[str, str]:
        """
        Returns data about the current timeline selection.

        :returns: a Tuple of the In and Out time.
        """
        pass

    def set_timeline_selection(self,
                               in_time: Optional[str],
                               play_start_marker_time: Optional[str] = None,
                               out_time: Optional[str] = None,
                               pre_roll_start_time: Optional[str] = None,
                               post_roll_stop_time: Optional[str] = None,
                               pre_roll_enabled: Optional[TripleBool] = None,
                               post_roll_enabled: Optional[TripleBool] = None,
                               update_video_to:
                               Optional[TimelineUpdateVideo] = None,
                               propagate_to_satellites:
                               Optional[TripleBool] = None,
                               location_type:
                               TimelineLocationType = TLType_TimeCode
                               ) -> None:
        """
        Set Selection at Timecode
        """
        pass

    # PT 2023.12
    # TODO add ImportVideo

    def select_memory_location(self, mem_loc_id: int) -> None:
        """
        Select a memory location given an index value
        """
        pass

    def set_track_mute_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the mute state of the specified tracks
        (except Video and MasterFader types of tracks).
        """
        pass

    def set_track_solo_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the solo state of the specified tracks
        (except Video and MasterFader types of tracks).
        """
        pass

    def set_track_solo_safe_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the solo safe state of the specified tracks
        (except Video and MasterFader types of tracks)
        """
        pass

    def set_track_record_enable_state(
            self,
            track_names: List[str],
            new_state: bool) -> None:
        """
        Sets the record enable state of the specified tracks
        (Audio, Instrument, Midi and VCA types of tracks only).
        """
        pass

    def set_track_record_safe_enable_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the record safe enable state of the specified tracks
        (Audio, Instrument, Midi and VCA types of tracks only).
        """
        pass

    def set_track_input_monitor_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the input monitor state of Audio, Instrument and VCA track types.
        """
        pass

    def set_track_smart_dsp_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the smart DSP state of the specified tracks
        (except Video, Midi, VCA and Basic Folder types of tracks).
        """
        pass

    def set_track_hidden_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the hidden state of the specified tracks.
        """
        pass

    def set_track_inactive_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Set the inactive state of the specified tracks (except Video tracks).
        """
        pass

    def set_track_frozen_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the frozen state of the specified tracks
        (Audio, Instrument, AuxInput and Routing Folder types of tracks only).
        """
        pass

    def set_track_online_state(self, track_name: str, new_state: bool) -> None:
        """
        Sets the online state of the specified track (Video tracks only).
        """
        pass

    def set_track_open_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the open state of the specified tracks (Folder tracks only).
        """
        pass

    # PT 2024.03

    def get_session_ids(self) -> dict[str, str]:
        """
        Provides originId, instanceId and
        parentId of the current opened session:

        originId is the main ID of the session (or project),
        and it remains the same in all variations of the session
        through Save As, Save Copy In, etc.
        instanceId is unique for each session variation.
        In a new/original session file, the instanceId is equal to originId.
        When variants are introduced via Save As,
        Save Copy In, and several others, instanceId is set to a new unique ID.
        parentId is set to the instanceId of the source session
        for sessions based off of a previous session.
        For new/original sessions, the parentId is set to zeros.
        That means parentId is equal to originId for first-generation variants,
        and is different for second and later generation variations.

        :returns: A dictionary containing the originId, instanceId,
        and parentId of the current opened session
        """
        pass

    # PT 2024.06

    def get_memory_locations_manage_mode(self) -> bool:
        """
        Returns the Memory Locations Manage Mode state
        (see menu Window -> Memory Locations in the UI).
        """
        pass

    def set_memory_locations_manage_mode(self, new_mode: bool) -> None:
        """
        Sets the Memory Locations Manage Mode
        (see menu Window -> Memory Locations in the UI).
        """
        pass

    def set_main_counter_format(
            self, new_loc_type: TimelineLocationType) -> None:
        """
        Sets the time format of the Main Counter.
        """
        pass

    def set_sub_counter_format(
            self, new_loc_type: TimelineLocationType) -> None:
        """
        Sets the time format of the Sub Counter.
        """
        pass

    def get_main_counter_format(self) -> dict[str, str]:
        """
        Gets the time format of the Main Counter
        as well as all possible options.
        """
        pass

    def get_sub_counter_format(self) -> dict[str, str]:
        """
        Gets the time format of the Sub Counter
        as well as all possible options.
        """
        pass

    def undo(self, depth: int = 1) -> dict[str, list[dict[str, str]]]:
        """
        Undoes the last number of operations, according to depth parameter.

        :returns: A dictionary of successfully undone operations
        """
        pass

    def redo(self, depth: int = 1) -> dict[str, list[str]]:
        """
        Redos the last number of operations, according to depth parameter.

        :returns: A dictionary of successfully redone operations
        """
        pass

    def undoall(self) -> dict[str, list[str]]:
        """
        Undoes all operations in Undo History.

        :returns: A dictionary of successfully undone operations
        """
        pass

    def redoall(self) -> dict[str, list[str]]:
        """
        Redoes all operations in Redo History.

        :returns: A dictionary of successfully redone operations
        """
        pass

    def clear_undo_queue(self) -> None:
        """
        Clears the undo queue.
        """
        pass

    def set_track_dsp_mode_safe_state(
            self, track_names: List[str], new_state: bool) -> None:
        """
        Sets the DSP Mode Safe state for the specified tracks.
        """
        pass

    def get_system_delay(self) -> int:
        """
        Get the current system delay.

        :returns: the delay in samples.
        """
        pass

    def group_clips(self) -> None:
        """
        Creates a new clip group based on the
        Edit selection made across tracks.
        """
        pass

    def ungroup_clips(self) -> None:
        """
        Reveals all underlying clips and any nested clip groups
        within a selected clip group,
        making them independent and editable.
        """
        pass

    def ungroup_all_clips(self) -> None:
        """
        Reveals all clips within a selected clip group
        and any of its nested clip groups,
        making them independent and editable.
        """
        pass

    def regroup_clips(self) -> None:
        """
        Reassembles a previously ungrouped clip group,
        including any nested clip groups,
        restoring its original structure.
        """
        pass

    def repeat_selection(self, repeats: int = 1) -> None:
        """
        Duplicate selected material by the number passed in to repeats
        """
        pass

    def duplicate_selection(self) -> None:
        """
        Copies a selection and places it immediately
        after the end of the selection.
        """
        pass

    # PT 2024.10

    def clear_all_memory_locations(self) -> None:
        """
        Clears all the memory locations in the session.
        """
        pass

    # PT 2025.6
    # TODO add GetTimeAsType, SubtractLocations
    # TODO add AddLengthToLocation, SubtractPositions,
    # TODO add AddLengthToPosition
    # TODO add ImportAudioToClipList, SpotClipsByID, GetClipList
    # TODO add GetMediaFileInfo, CreateAudioClips,
    # TODO add GetExportMixSourceList
    # TODO add BounceTrack

    def get_monitor_output_path(self) -> str:
        """
        Gets monitor output path from I/O Setup.

        :returns: a string containing the monitor output path
        """
        pass

    def get_edit_selection(
            self, loc_type: TimelineLocationType = TLType_TimeCode
                           ) -> Tuple[str, str]:
        """
        Returns data about the current edit selection.

        :returns: a Tuple of the In and Out time.
        """
        pass

    # PT 2025.10
    # TODO add CreateSignalPath,
    # TODO add SetTrackMainOutputAssignments,
    # TODO add SetTrackColor, GetTrackPlaylists, SetTrackTimebase,
    # TODO add GetColorPalette

    # TODO add DeleteTracks
    # TODO add WriteSelectedTranscriptionToJSONFile
    # TODO add CreateBatchJob, GetBatchJobStatus, CompleteBatchJob,
    # TODO add CancelBatchJob
