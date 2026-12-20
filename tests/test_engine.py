import numpy as np
from engine import Scene

def test_scene_renders_rgb_frame():
    scene = Scene(180, 320, 3, 5)
    color, kind, emit, bloom, glow = scene.render(0.0)
    assert color.ndim == 3 and color.shape[-1] == 3
    assert kind.shape == color.shape[:2]
    assert emit.shape == color.shape
    assert np.isfinite(color).all()
    assert 0.0 <= bloom <= 1.0
    assert 0.0 <= glow <= 1.0
