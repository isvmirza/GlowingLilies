# Glowing Lilies — Android port

This repository preserves the original 898-line Python renderer at `desktop/glowing_lilies.py` and contains an initial Android/Kivy port.

## Android preview

- Portrait interface
- Live animated flower scene
- Touch controls: pause/resume and reset
- Uses the original scene-generation code in `engine.py`

## Build from GitHub Actions

Push to `main` or run **Actions → Build Android APK → Run workflow**. When the workflow succeeds, download the `glowing-lilies-debug-apk` artifact and install the APK on an Android device.

## Current limitations

This first Android port is a preview build. It does **not** yet include MP4 export. The original desktop MP4 writer uses imageio/FFmpeg and cannot be assumed to work inside Android. Android video encoding needs a separate, device-tested MediaCodec implementation. The APK must pass the GitHub Actions build before it is considered installable.

## Original desktop version

`desktop/glowing_lilies.py` is the unmodified original desktop application.
