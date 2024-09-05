from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.uix.button import Button

class Uygulamam(App):
    def build(self):
        Window.fullscreen = 'auto'
        
        sm = ScreenManager()
        sm.add_widget(AnaEkran(name='main'))
        sm.add_widget(YolculuklarımBos(name='yolculuklarim'))
        
        return sm
        
class AnaEkran(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')
        img = Image(source='ana_ekran.png', allow_stretch=True, keep_ratio=False)
        
        #buton
        button = Button(
            size_hint=(None, None),
            size=(518, 143),
            background_color=(1, 1, 1, 1),
            pos=(540,487)
        )
        button.bind(on_press=self.go_to_yolculuklarim)
        
        layout.add_widget(img)
        self.add_widget(button)
        self.add_widget(layout)
        
    def go_to_yolculuklarim(self, instance):
        self.manager.current = 'yolculuklarim'
        
class YolculuklarımBos(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        layout = BoxLayout(orientation='vertical')
        img = Image(source='seferlerim_bos.png', allow_stretch=True, keep_ratio=False)
        layout.add_widget(img)
        self.add_widget(layout)

class YolculuklarımDolu(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        layout = BoxLayout(orientation='vertical')
        img = Image(source='seferlerim_dolu.png', allow_stretch=True, keep_ratio=False)
        layout.add_widget(img)
        self.add_widget(layout)
        
        #buton
        button = Button(
            size_hint=(None, None),
            size=(518, 143),
            background_color=(1, 1, 1, 1),
            pos=(540,487)
        )
        
if __name__ == '__main__':
    Uygulamam().run()
