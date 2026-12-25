from kivy.uix.accordion import FloatLayout
from kivy.app import App
from kivy.uix.bubble import Image
from kivy.animation import Animation
from kivy.metrics import dp, sp

import random




class Particle(Image):
    def __init__(self, lifespan = 1, **kwargs):
        super().__init__(**kwargs)
        self.lifespan = lifespan
        self.animate()

    def animate(self):
        self.size_change = random.randint(int(self.width - self.width/2), int(self.width - self.width/2))
        self.animation = Animation(x = self.pos[0] + random.randint(-150, 150), y = self.pos[1] + random.randint(-150, 150), size = (dp(self.size_change), dp(self.size_change)), d = 0.5)
        self.animation.start(self)
        self.animation.on_complete = lambda _: self.parent.remove_widget(self)


    def transform(self):
        ...

    def randomisation(self):
        ...


class ParticleTestApp(App):
    def build(self):
        layout = ParticleLayer()
        
        return layout

class ParticleLayer(FloatLayout):
    def __init__(self, source, particle_width, **kwargs):
        super().__init__(**kwargs)
        self.source = source
        self.particle_width = particle_width
    def on_touch_down(self, touch):
        for i in range(random.randint(10, 25)):
            self.add_widget(Particle(source = self.source, x = touch.pos[0] - self.particle_width/2, y = touch.pos[1] - self.particle_width/2, size_hint=(None, None), width=self.particle_width, height=self.particle_width))
        
