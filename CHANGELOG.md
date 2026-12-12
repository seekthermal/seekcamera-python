# CHANGELOG

## v1.4.0

Release of the Python language bindings for the Seek Thermal SDK 4.X and 5.X.

Not yet released.

Highlights
* Support for the Seek Thermal SDK 5.X and Eagle cores; the SDK 4.X is still supported
* Bug fix for the SDK runtime version check, which compared the major, minor and patch numbers one by one and rejected the SDK 5.1.0
* New APIs to wrap the frame flip APIs added to the C SDK 5.X (`frame_flip_horizontal`, `frame_flip_vertical`)
* APIs that the loaded SDK does not have raise `SeekCameraNotSupportedError`: `thermography_window` with the SDK 5.X, which removed it, and the frame flip APIs with the SDK 4.X
* The examples pair a camera that connects with the event `READY_TO_PAIR`, then use it like a connected camera
* New enumerated values of the SDK 5.X: `SeekCameraPipelineMode.EAGLE`, `SeekCameraAGCMode.LEGACY_HISTEQ`, `SeekCameraIOType.VIDEO`
* Bug fix for values of the SDK that the enumerated types do not know: they become a member named `UNKNOWN_<value>` instead of raising `ValueError`, as `pipeline_mode` did for every Eagle core
* Bug fix for the chip ID, serial number and core part number: bytes that are not text no longer raise, and a field with control characters gives an empty string (the serial number of an Eagle core with the SDK 5.1.0)
* Bug fix for comparing cameras: `SeekCamera` objects compare by their SDK handle, can be compared with other objects such as `None`, and are hashable
* Bug fix for the camera list of the manager, which kept a disconnected camera if the event callback raised
* Bug fix for the size of the frame header, which was one byte larger than the header of the SDK
* Removed `SeekCameraFrameHeader.sharpen_correction_filter_state`: the SDK does not store this state in the frame header, so it always returned `DISABLED`; use `SeekCamera.get_filter_state`
* `SeekFrame.header` returns a copy, so that a header can be kept after the frame callback has returned; `SeekFrame.data` is still a view of SDK memory that is only valid inside the callback
* Bug fix for the OpenCV examples, which used frame data after the frame callback had returned
* Bug fix for the callback types, which were declared as returning a pointer although the callbacks of the SDK return nothing
* Pillow is listed in the requirements of the examples
* Errors carry the status code of the SDK in the attribute `status` and the text of the SDK as their message, e.g. `SeekCameraTimeoutError: device communication timeout (status -7)`; they had neither
* `error_from_status` returns an instance instead of a class, so the event status of an `ERROR` event is an instance of `SeekCameraError`; compare it with `isinstance`
* Clear errors when the SDK library cannot be loaded: they name the searched folder and `SEEKTHERMAL_LIB_DIR` and include the reason given by the operating system
* Bug fix for the search of the installed SDK on Windows, which compared the versions as text and preferred 4.9.0 to 4.10.0
* Bug fix for a failed attempt to load the SDK library, after which the next attempt returned without an error and used a library that was not set up
* Bug fix for `SeekCameraColorPaletteData`: every iteration has an iterator of its own (nested loops ended early), any iterable is accepted as data and copied, `__next__` is removed
* `set_color_palette_data` raises `SeekCameraInvalidParameterError` if the palette data does not have 256 color values
* Type hints for the public API; the package is marked as typed (`py.typed`) and lists its API in `__all__`

# v1.3.0

Fourth stable release of the Python language bindings for the Seek Thermal SDK 4.X.

Released on 06/06/2023.

Highlights
* New APIs to wrap Pipeline APIs added to the C SDK (Seek Vision, Legacy, Lite)
* Adjust API to wrap Linear AGC Min & Max APIs modified in the C SDK
* New API to wrap the Sharpening Filter added to the C SDK
* New API to wrap the HistEQ ROI APIs added to the C SDK
* New example added which includes Video Recording

## v1.2.0

Third stable release of the Python language bindings for the Seek Thermal SDK 4.X.

Released on 07/06/2022

Highlights
* New APIs to wrap AGC APIs added to the C SDK (HistEQ, Linear)
* New APIs to wrap frame locking APIs added to the C SDK
* Bug fix for `cseekcamera_store_app_resources` which did not match the C API signature
* Bug fix for `cseekcamera_load_app_resources` which did not match the C API signature
* Bug fix for `SeekFrame.is_empty` API which accessed invalid `.value` attribute for bool type

## v1.1.1

Stable patch release for v1.1.X.

Released on 06/24/2021.

Highlights
* Bug fix for invalid argtypes assignment in seekcamera_set_temperature_unit CDLL stub.
* Bug fix for missing conversions of enumerated integers to higher-level SeekCamera objects.

## v1.1.0

Second stable release of the Python language bindings for the Seek Thermal SDK 4.X.

Released on 06/01/2021.

Highlights
* New feature for creating user-defined color palettes
* Bug fixes and improvements released in 4.1; see SDK release notes for more

## v1.0.0

First stable release of the Python language bindings for the Seek Thermal SDK 4.X.

Released on 05/20/2021.

Highlights
* Asynchronous event driven API that is fast and responsive
* Ability to use multiple cameras in one SDK instance
* Common set of APIs for both Mosaic and Micro Core cameras
* Robust error handling and logging interface
* Numerous frame output formats
* Example applications to learn and get started
