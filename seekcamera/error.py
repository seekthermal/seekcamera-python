# Copyright 2021 Seek Thermal Inc.
#
# Original author: Michael S. Mead <mmead@thermal.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


from typing import Any, Optional

from seekcamera import _clib


def _status_message(status: int) -> str:
    """Describes a status code of the C API.

    Parameters
    ----------
    status: int
        Integer status code returned by the C API.

    Returns
    -------
    str
        Text of the SDK for the status code, followed by the status code. Only the
        status code if the SDK library is not loaded.
    """
    text = _clib.cseekcamera_error_get_str(status)
    if not text:
        return "status {}".format(status)

    return "{} (status {})".format(text.decode("utf-8", errors="replace"), status)


class SeekCameraError(Exception):
    """Base class for SeekCamera errors.

    An error that is raised without arguments describes itself with the text that
    the SDK has for its status code, e.g. "device communication timeout (status -7)".

    Attributes
    ----------
    status: Optional[int]
        Status code of the C API that the error stands for. None for a
        SeekCameraError that was not made from a status code.
    """

    status = None  # type: Optional[int]

    def __init__(self, *args: Any) -> None:
        if not args and self.status is not None:
            args = (_status_message(self.status),)

        super(SeekCameraError, self).__init__(*args)


class SeekCameraDeviceCommunicationError(SeekCameraError):
    """Raised when device communication fails."""

    status = -1


class SeekCameraInvalidParameterError(SeekCameraError):
    """Raised when an invalid parameter is passed."""

    status = -2


class SeekCameraPermissionsError(SeekCameraError):
    """Raised when a permissions error occurs."""

    status = -3


class SeekCameraNoDeviceError(SeekCameraError):
    """Raised when a command is issued and there is not device."""

    status = -4


class SeekCameraDeviceNotFoundError(SeekCameraError):
    """Raised when a device is expected to be found but is not."""

    status = -5


class SeekCameraDeviceBusyError(SeekCameraError):
    """Raised when a request is made but the device is busy."""

    status = -6


class SeekCameraTimeoutError(SeekCameraError):
    """Raised when an operation times out."""

    status = -7


class SeekCameraOverflowError(SeekCameraError):
    """Raised when overflow is detected."""

    status = -8


class SeekCameraUnknownRequestError(SeekCameraError):
    """Raised when an unknown request is made."""

    status = -9


class SeekCameraInterruptedError(SeekCameraError):
    """Raised when an operation is interrupted."""

    status = -10


class SeekCameraOutOfMemoryError(SeekCameraError):
    """Raised when the host runs out of memory."""

    status = -11


class SeekCameraNotSupportedError(SeekCameraError):
    """Raised when a request is made but it is not supported."""

    status = -12


class SeekCameraOtherError(SeekCameraError):
    """Raised when an unknown error occurs."""

    status = -99


class SeekCameraCannotPerformRequestError(SeekCameraError):
    """Raised when a request cannot be performed."""

    status = -103


class SeekCameraFlashAccessFailure(SeekCameraError):
    """Raised when flash access fails."""

    status = -104


class SeekCameraImplementationError(SeekCameraError):
    """Raised when there is an implementation error."""

    status = -105


class SeekCameraRequestPendingError(SeekCameraError):
    """Raised when a request is already pending."""

    status = -106


class SeekCameraInvalidFirmwareImageError(SeekCameraError):
    """Raised when an invalid firmware image is encountered."""

    status = -107


class SeekCameraInvalidKeyError(SeekCameraError):
    """Raised when an invalid key is encountered."""

    status = -108


class SeekCameraSensorCommunicationError(SeekCameraError):
    """Raised when sensor communication fails."""

    status = -109


class SeekCameraOutOfRangeError(SeekCameraError):
    """Raised when a value is out of range."""

    status = -301


class SeekCameraVerifyFailedError(SeekCameraError):
    """Raised when a verification function fails."""

    status = -302


class SeekCameraSystemCallFailedError(SeekCameraError):
    """Raised when a generic system call fails."""

    status = -303


class SeekCameraFileDoesNotExistError(SeekCameraError):
    """Raised when file does not exist but should."""

    status = -400


class SeekCameraDirectoryDoesNotExistError(SeekCameraError):
    """Raised when a directory does not exist but should."""

    status = -401


class SeekCameraFileReadFailedError(SeekCameraError):
    """Raised when a file read fails."""

    status = -402


class SeekCameraFileWriteFailedError(SeekCameraError):
    """Raised when a file write fails."""

    status = -403


class SeekCameraNotImplementedError(SeekCameraError):
    """Raised when a function is not implemented."""

    status = -1000


class SeekCameraNotPairedError(SeekCameraError):
    """Raised when a function is called on a non-paired device."""

    status = -1001


def is_error(status: int) -> bool:
    """Checks if the input status code is an error or not.

    Parameters
    ----------
    status: int
        Integer status code returned by the C API.

    Returns
    -------
    bool
        True if the status code corresponds to an error; false otherwise.
    """
    return status != 0


def error_from_status(status: int) -> SeekCameraError:
    """Makes an instance of the SeekCamera error class for a status code.

    The error carries the status code and describes itself with the text that the SDK
    has for it. A status code without a class of its own gives a SeekCameraError.

    Parameters
    ----------
    status: int
        Integer status code returned by the C API.

    Returns
    -------
    SeekCameraError
        Instance of the base class or of a derived class.

    Raises
    ------
    SeekCameraInvalidParameterError
        If the input status code does not correspond to an error.
    """
    if not is_error(status):
        raise SeekCameraInvalidParameterError

    for cls in SeekCameraError.__subclasses__():
        if cls.status == status:
            return cls()

    error = SeekCameraError(_status_message(status))
    error.status = status
    return error
