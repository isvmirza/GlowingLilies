# Glowing Lilies

The original 898-line Python animation source is preserved at `desktop/glowing_lilies.py`.

## Original desktop run

Requirements: Python 3, pygame, numpy, and imageio with FFmpeg support for MP4 export.

```bash
python -m pip install pygame numpy "imageio[ffmpeg]"
python desktop/glowing_lilies.py
```

## Android port

The original program uses pygame surfaces, pygame font rendering, NumPy pixel processing, and imageio/FFmpeg video writing. These desktop APIs cannot simply be wrapped in an APK. An Android version needs a compatible rendering/input layer and a tested Android MP4 export implementation.

The Android port and APK build workflow are not yet implemented. No installable APK is available yet.
