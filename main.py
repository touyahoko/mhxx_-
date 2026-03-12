
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
import threading
import rng_core

class Root(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.label = Label(text="MHXX RNG Tool", size_hint=(1,0.3))
        self.add_widget(self.label)

        btn = Button(text="Run RNG Search")
        btn.bind(on_press=self.run_rng)
        self.add_widget(btn)

    def run_rng(self, instance):
        self.label.text = "Running... (check console log)"
        threading.Thread(target=rng_core.main, daemon=True).start()

class MHXXApp(App):
    def build(self):
        return Root()

if __name__ == "__main__":
    MHXXApp().run()
