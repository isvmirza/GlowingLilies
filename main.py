__version__ = "0.1.0"

import time
import numpy as np
from kivy.app import App
from kivy.clock import Clock
from kivy.graphics.texture import Texture
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label

from engine import Scene, BACKGROUND

class LilyPreview(Image):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.allow_stretch = True
        self.keep_ratio = True
        self.texture = Texture.create(size=(360, 640), colorfmt="rgb")
        self.texture.flip_vertical()
        self.paused = False
        self.seconds = 0.0
        self.last = time.monotonic()
        self.scene = Scene(360, 640, 6, 10)
        self.event = Clock.schedule_interval(self.update_frame, 1.0 / 20.0)

    def update_frame(self, dt):
        now = time.monotonic()
        elapsed = min(now - self.last, 0.1)
        self.last = now
        if not self.paused:
            self.seconds += elapsed
        color, kind, emit, bloom, glow = self.scene.render(self.seconds)
        # Scene returns an RGB cell grid; upscale is handled by the GPU texture filter.
        frame = np.ascontiguousarray(np.repeat(np.repeat(np.clip(color, 0, 255).astype(np.uint8), 10, axis=0), 6, axis=1))
        self.texture.blit_buffer(frame.tobytes(), colorfmt="rgb", bufferfmt="ubyte")
        self.canvas.ask_update()

    def toggle_pause(self):
        self.paused = not self.paused
        return self.paused

    def reset(self):
        self.seconds = 0.0
        self.last = time.monotonic()

class GlowingLiliesApp(App):
    title = "Glowing Lilies"

    def build(self):
        root = BoxLayout(orientation="vertical", spacing=8, padding=10)
        title = Label(text="[b]GLOWING LILIES[/b]\n[color=ff78b7]Animated flower artwork[/color]",
                      markup=True, size_hint_y=None, height=64)
        root.add_widget(title)
        self.preview = LilyPreview()
        root.add_widget(self.preview)
        controls = BoxLayout(size_hint_y=None, height=54, spacing=8)
        self.pause_button = Button(text="Duraklat")
        self.pause_button.bind(on_release=self.on_pause)
        reset_button = Button(text="Sıfırla")
        reset_button.bind(on_release=lambda *_: self.preview.reset())
        controls.add_widget(self.pause_button)
        controls.add_widget(reset_button)
        root.add_widget(controls)
        self.status = Label(text="Animasyon çalışıyor", size_hint_y=None, height=32)
        root.add_widget(self.status)
        return root

    def on_pause(self, *_):
        paused = self.preview.toggle_pause()
        self.pause_button.text = "Devam et" if paused else "Duraklat"
        self.status.text = "Duraklatıldı" if paused else "Animasyon çalışıyor"

if __name__ == "__main__":
    GlowingLiliesApp().run()
