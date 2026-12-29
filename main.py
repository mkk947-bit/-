from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.checkbox import CheckBox
from kivy.clock import Clock
from kivy.core.window import Window

Window.clearcolor = (0.09, 0.11, 0.14, 1)

class EnergyReleaseApp(App):
    def build(self):
        self.title = "Negative Energy Release"
        self.seconds = 0
        self.timer_event = None

        tabs = TabbedPanel(do_default_tab=False, tab_width=160)

        # Tab 1: Physical Release & Timer
        tab1 = TabbedPanelItem(text="1. Physical")
        layout1 = BoxLayout(orientation="vertical", padding=20, spacing=15)
        
        self.timer_label = Label(text="00:00", font_size="48sp", bold=True, color=(0.2, 0.8, 0.6, 1))
        self.guide_label = Label(
            text="Breathing Exercise:\n2 Quick Inhales (Nose) + 1 Long Exhale (Mouth)\nRepeat 5 times",
            halign="center", font_size="18sp"
        )
        
        btn_row = BoxLayout(size_hint_y=None, height=60, spacing=10)
        btn_start = Button(text="Start 60s Timer", background_color=(0.1, 0.6, 0.4, 1))
        btn_start.bind(on_press=lambda x: self.start_timer(60))
        
        btn_pmr = Button(text="Muscle Hold (5s)", background_color=(0.2, 0.5, 0.8, 1))
        btn_pmr.bind(on_press=lambda x: self.start_timer(5))
        
        btn_stop = Button(text="Reset", background_color=(0.8, 0.2, 0.2, 1))
        btn_stop.bind(on_press=self.stop_timer)

        btn_row.add_widget(btn_start)
        btn_row.add_widget(btn_pmr)
        btn_row.add_widget(btn_stop)

        layout1.add_widget(self.guide_label)
        layout1.add_widget(self.timer_label)
        layout1.add_widget(btn_row)
        tab1.add_widget(layout1)

        # Tab 2: Brain Dump (Self-Destructing Journal)
        tab2 = TabbedPanelItem(text="2. Brain Dump")
        layout2 = BoxLayout(orientation="vertical", padding=20, spacing=15)
        
        info2 = Label(text="Write everything bothering you freely, then destroy it:", size_hint_y=None, height=40)
        self.dump_input = TextInput(hint_text="Type your thoughts here...", font_size="18sp", multiline=True)
        
        btn_burn = Button(text="Destroy & Clear Thoughts", size_hint_y=None, height=60, background_color=(0.9, 0.2, 0.2, 1))
        btn_burn.bind(on_press=self.burn_thoughts)

        layout2.add_widget(info2)
        layout2.add_widget(self.dump_input)
        layout2.add_widget(btn_burn)
        tab2.add_widget(layout2)

        # Tab 3: Environment & Daily Shield Checklist
        tab3 = TabbedPanelItem(text="3. Daily Reset")
        layout3 = BoxLayout(orientation="vertical", padding=20, spacing=10)
        
        tasks = [
            "Wash face with cold water",
            "Clean desk or delete 10 unused phone files",
            "No social media/news for 2 hours",
            "15-min walk outdoors without phone",
            "Drink a full glass of water"
        ]
        
        for task in tasks:
            row = BoxLayout(size_hint_y=None, height=50, spacing=10)
            cb = CheckBox(size_hint_x=None, width=50)
            lbl = Label(text=task, halign="left", valign="middle")
            lbl.bind(size=lbl.setter('text_size'))
            row.add_widget(cb)
            row.add_widget(lbl)
            layout3.add_widget(row)

        tab3.add_widget(layout3)

        tabs.add_widget(tab1)
        tabs.add_widget(tab2)
        tabs.add_widget(tab3)
        return tabs

    def start_timer(self, duration):
        self.stop_timer(None)
        self.seconds = duration
        self.update_timer_display()
        self.timer_event = Clock.schedule_interval(self.tick, 1)

    def tick(self, dt):
        self.seconds -= 1
        self.update_timer_display()
        if self.seconds <= 0:
            self.stop_timer(None)
            self.timer_label.text = "DONE!"

    def update_timer_display(self):
        mins, secs = divmod(self.seconds, 60)
        self.timer_label.text = f"{mins:02d}:{secs:02d}"

    def stop_timer(self, instance):
        if self.timer_event:
            self.timer_event.cancel()
            self.timer_event = None
        self.timer_label.text = "00:00"

    def burn_thoughts(self, instance):
        self.dump_input.text = ""
        self.dump_input.hint_text = "Destroyed! Your mind is clear now."

if __name__ == "__main__":
    EnergyReleaseApp().run()
