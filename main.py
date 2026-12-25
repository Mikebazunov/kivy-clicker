from kivy.uix.accordion import FloatLayout
from kivy.app import App #импортируем приложение
from kivy.uix.button import Button #импортируем кнопку
from kivy.uix.label import Label #импортируем надпись
from kivy.uix.boxlayout import BoxLayout #импорт "коробочки", где все компонуется
from kivy.uix.screenmanager import ScreenManager, Screen #импорт экранов
from kivy.uix.screenmanager import WipeTransition
from kivy.properties import NumericProperty
from kivy.animation import Animation
from kivy.metrics import dp, sp
from kivy.clock import Clock
import particles





from kivy.config import Config

Config.set('graphics', 'resizable', '0')
Config.set('graphics', 'width', '342')
Config.set('graphics', 'height', '456')







class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def start_game(self):
        self.manager.current = "game"

    def go_to_shop(self):
        self.manager.current = "shop"

    def go_to_settings(self):
        self.manager.current = "settings"

class Rock(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.health = 100
        self.opacity = 1
        self.destroyed = False
        self.register_event_type("on_hit")
        self.anim = Animation(size = (dp(245), dp(320)), d = 0.05, transition = "out_bounce")
        self.anim += Animation(size = (dp(225), dp(300)), d = 0.05)
        self.play = False
        self.emitent = Emitent()
        self.add_widget(self.emitent)
        self.bind(pos=self.emitent.setter('pos'), size=self.emitent.setter('size'))
        
    def hit(self, *args):
        self.health -= 1
        self.opacity -= 0.01
        if self.health == 0:
            self.destroyed = True
        else:
            self.destroyed = False
        self.dispatch("on_hit", self.destroyed)
        if not self.play:
            self.anim.start(self)
            self.play = True
            self.anim.on_complete = lambda _: setattr(self, "play", False)

    def on_hit(self, destroyed):
        pass

    def resurrect(self):
        self.health = 100
        self.opacity = 1 
        self.destroyed = False        
        
class Changer(Button):
    def on_press(self):
        ...

class ShopCard(Button):
    def on_press(self):
        ...

class Emitent(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_widget(particles.ParticleLayer("assets/images/grape_berry.png", 30))
        self.add_widget(particles.ParticleLayer("assets/images/wine_splashes.png", 30))
        

class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
    def go_to_menu(self):
        self.manager.current = "menu"
    
    def go_to_shop(self):
        self.manager.current = "shop"

    def start_game(self):
        self.manager.current = "game"
    

class GameScreen(Screen):
    clicks = NumericProperty(0)
    score = NumericProperty(0)
    click_power = NumericProperty(0)
    hp = NumericProperty(100)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        

    def handle_click(self, *args):
        self.clicks += 1
        self.clicks += self.click_power
        self.hp -= 1
        if args[1]:
            self.ids.rock.resurrect()
            self.ids.rock.health = 100
            self.hp = 100

    def go_to_menu(self):
        self.manager.current = "menu"

    def go_to_shop(self):
        self.manager.current = "shop"

    def go_to_settings(self):
        self.manager.current = "settings"

    def adding_periodic(self, time):
        self.enchances_periodic = [0, 2, 0, 3, 0, 5, None]
        self.clicks += self.enchances_periodic[self.manager.get_screen('shop').count]


    def contract(self):
        self.enchances = [0, 0, 2, 0, 5, 10, None]
        self.click_power += self.enchances[self.manager.get_screen('shop').count]




class ShopScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.count = 0
        self.requirements = [0, 50, 123, 256, 512, 789, None]
        self.intervals = [1, 2, 1, 3, 1, 5, None]

    def go_to_menu(self):
        self.manager.current = "menu"

    def start_game(self):
        self.manager.current = "game"

    def go_to_settings(self):
        self.manager.current = "settings"

    def evolve(self):
        self.manager.get_screen('game').clicks -= self.requirements[self.count]
        self.count += 1
        self.ids.shop_card.background_normal = f"assets/images/contract_{self.count + 1}.png"
        self.ids.shop_card.background_down = f"assets/images/contract_{self.count + 1}_dark.png"
        self.manager.get_screen('game').contract()
        Clock.schedule_interval(self.manager.get_screen('game').adding_periodic, self.intervals[self.count])

        
        




class ClickerApp(App): #класс, объект которого - приложение
   def build(self): #здесь происходит сборка приложения
    manager = ScreenManager(transition = WipeTransition(duration = 1))

    manager.add_widget(MenuScreen(name="menu"))
    manager.add_widget(GameScreen(name="game"))
    manager.add_widget(ShopScreen(name="shop"))
    manager.add_widget(SettingsScreen(name="settings"))

    return manager





app = ClickerApp()
app.run()

