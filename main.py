from kivy.app import App #импортируем приложение
from kivy.uix.button import Button #импортируем кнопку
from kivy.uix.label import Label #импортируем надпись
from kivy.uix.boxlayout import BoxLayout #импорт "коробочки", где все компонуется
from kivy.uix.screenmanager import ScreenManager, Screen #импорт экранов
from kivy.uix.screenmanager import WipeTransition
from kivy.properties import NumericProperty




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

    def hit(self, *args):
         self.health -= 1
         self.opacity -= 0.01
         if self.health == 0:
              self.destroyed = True
         self.dispatch("on_hit", self.destroyed)
         print("-)")

    def on_hit(self, destroyed):
         pass

    def resurrect(self):
         self.hp = 100
         self.opacity = 1
         
        
class Changer(Button):
    # def __init__(self, **kwargs):
    #     super().__init__(**kwargs)

    def on_press(self):
        ...
        # print(self.parent.parent)
        # self.parent.parent.handle_click()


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
    click_power = NumericProperty(1)
    hp = NumericProperty(100)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def handle_click(self, *args):
        self.clicks += self.click_power
        self.hp -= 1
        self.click_power = 1 + (self.clicks // 10)
        if args[1]:
             self.ids.rock.resurrect()
             self.hp = 100

    def go_to_menu(self):
        self.manager.current = "menu"

    def go_to_shop(self):
            self.manager.current = "shop"

    def go_to_settings(self):
            self.manager.current = "settings"

class ShopScreen(Screen):
    def go_to_menu(self):
        self.manager.current = "menu"

    def start_game(self):
              self.manager.current = "game"

    def go_to_settings(self):
            self.manager.current = "settings"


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

