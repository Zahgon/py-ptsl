"""
ptsl Utilities - Utility functions for working with types
"""

from typing import Tuple, Optional, Dict
from fractions import Fraction

import ptsl.PTSL_pb2 as pt
from ptsl.PTSL_pb2 import SessionTimeCodeRate, SessionFeetFramesRate, \
    SessionRatePull, SampleRate


def timecode_info(
        session_rate: 'SessionTimeCodeRate'
) -> Tuple[Fraction, bool]:
    """
    For the given :class:`~ptsl.PTSL_pb2.SessionTimeCodeRate` enumeration
    value, returns a library-agnostic description that can be used for time
    arithmetic.

    The first element in the return :class:`tuple` is the duration of a frame
    in the given ``session_rate`` as a fractional number of seconds. The
    second element is a `bool` which is `True` if the ``session_rate`` is
    drop-frame.

    :param session_rate: The session rate value.
    :returns: a Tuple of (`frame duration`, `is drop frame`)
    """
    pass


def feet_frames_info(feet_frames_rate: 'SessionFeetFramesRate') -> Fraction:
    """
    For the given :class:`~ptsl.PTSL_pb2.SessionFeetFramesRate` enumeration
    value, returns a library-agnostic description that can be used for time
    arithmetic.

    :param feet_frames_rate: The session feet+frames rate value.
    :returns: The duration of a frame in the given rate, as a fractional number
    of seconds.
    """
    pass


def sample_rate_enum(sample_rate: Optional[int]) -> 'SampleRate':
    """
    Get the symbolic sample rate from the `SampleRate` enum from
    an integer.

    .. note:: A `sample_rate` not in the enumeration will be returned
        as `SR_None`
    """
    pass


def sample_rate_info(sample_rate: 'SampleRate') -> Optional[int]:
    """
    Get the sample rate for a :class:`~ptsl.PTSL_pb2.SampleRate` as an
    integer.

    .. note:: The :attr:`~ptsl.PTSL_pb2.SampleRate.SR_None` value will be
        returned as a `None`
    """
    pass


def pull_rate_info(rate_pull: 'SessionRatePull') -> Tuple[int, int]:
    """
    For the given :class:`~ptsl.PTSL_pb2.SessionRatePull` enumeration value,
    returns a library-agnostic description that can be used for time
    arithmetic.

    Returns a Tuple where ``retval[0]`` can be multiplied by 4% to give the
    4% pull value (as when converting 24fps and 25fps playback), and
    ``retval[1]`` can be multiplied by 0.1% to give the 0.1% pull value (as
    when converting NTSC to integral frame rates).

    :param rate_pull: The rate pull.
    :returns: A Tuple of (:class:`int`, :class:`int`)
    """
    pass
