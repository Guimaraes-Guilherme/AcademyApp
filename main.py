from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder

Builder.load_file("academia.kv")

class MainWidget(BoxLayout):
    pass

class AcademiaApp(App):
    def build(self):
        return MainWidget()

if __name__ == "__main__":
    AcademiaApp().run()
