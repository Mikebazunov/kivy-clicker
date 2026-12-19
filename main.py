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
        self.add_widget(particles.ParticleLayer())
        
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

    def contract_1(self, time):
        self.clicks += 2

    def contract_2(self):
        self.click_power += 2

    def contract_3(self, time):
        self.clicks += 5

    def contract_4(self):
        self.click_power += 5

    def contract_5_periodic(self, time):
        self.clicks += 10

    def contract_5(self):
        self.click_power += 10

class ShopScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.requirement = 50
        self.count = 1

    def go_to_menu(self):
        self.manager.current = "menu"

    def start_game(self):
        self.manager.current = "game"

    def go_to_settings(self):
        self.manager.current = "settings"

    def evolve_to_2(self):
        self.ids.shop_card.background_normal = "assets/images/contract_2.png"
        self.ids.shop_card.background_down = "assets/images/contract_2_dark.jpeg"
        self.manager.get_screen('game').clicks -= self.requirement
        self.requirement = 123
        self.count += 1

        Clock.schedule_interval(self.manager.get_screen('game').contract_1, 2)

    def evolve_to_3(self):
        self.ids.shop_card.background_normal = "assets/images/contract_3.png"
        self.ids.shop_card.background_down = "assets/images/contract_3_dark.jpeg"
        self.manager.get_screen('game').clicks -= self.requirement
        self.requirement = 256
        self.count += 1

        self.manager.get_screen('game').contract_2()

    def evolve_to_4(self):
        self.ids.shop_card.background_normal = "assets/images/contract_4.png"
        self.ids.shop_card.background_down = "assets/images/contract_4_dark.jpeg"
        self.manager.get_screen('game').clicks -= self.requirement
        self.requirement = 333
        self.count += 1

        Clock.schedule_interval(self.manager.get_screen('game').contract_3, 3)

    def evolve_to_5(self):
        self.ids.shop_card.background_normal = "assets/images/contract_5.png"
        self.ids.shop_card.background_down = "assets/images/contract_5_dark.jpeg"
        self.manager.get_screen('game').clicks -= self.requirement
        self.requirement = 512
        self.count += 1

        self.manager.get_screen('game').contract_4()

    def evolve(self):
        self.manager.get_screen('game').clicks -= self.requirement
        Clock.schedule_interval(self.manager.get_screen('game').contract_5_periodic, 5)
        self.manager.get_screen('game').contract_5()
        self.count += 1
        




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

