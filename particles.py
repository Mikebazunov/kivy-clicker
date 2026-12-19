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
        self.size_change = random.randint(25, 75)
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
    def on_touch_down(self, touch):
        for i in range(random.randint(10, 25)):
            self.add_widget(Particle(source = "assets/images/spark.webp", x = touch.pos[0] - 25, y = touch.pos[1] - 25, size_hint=(None, None), width=50, height=50))
        
