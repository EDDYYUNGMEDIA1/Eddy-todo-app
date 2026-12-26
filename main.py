"""EDDY YUNG MEDIA - Todo App. Run in Pydroid 3 (install kivy from Pip)."""
import json
import os

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex as hexc

NAVY, CARD, GOLD = hexc("#0D1B3D"), hexc("#1B2D5C"), hexc("#F2B705")
WHITE, MUTED, RED = hexc("#FFFFFF"), hexc("#9AA8C7"), hexc("#C8463D")


def button(text, color, on_press, text_color=WHITE, **kw):
    b = Button(text=text, background_normal="", background_color=color,
               color=text_color, bold=True, font_size=sp(14), **kw)
    b.bind(on_release=lambda *_: on_press())
    return b


def label(text, size, color, height, **kw):
    lb = Label(text=text, font_size=sp(size), color=color, size_hint_y=None,
               height=dp(height), halign="left", valign="middle", **kw)
    lb.bind(size=lambda w, s: setattr(w, "text_size", s))
    return lb


class EddyTodoApp(App):
    title = "Eddy Yung Media Todo"

    def build(self):
        Window.clearcolor = NAVY
        Window.softinput_mode = "below_target"
        self.path = os.path.join(self.user_data_dir, "tasks.json")
        self.tasks = self.load()

        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))
        root.add_widget(label("EDDY YUNG MEDIA", 26, GOLD, 40, bold=True))
        root.add_widget(label("Todo list", 16, WHITE, 24))
        self.summary = label("", 13, MUTED, 22)
        root.add_widget(self.summary)

        row = BoxLayout(size_hint_y=None, height=dp(52), spacing=dp(8))
        self.entry = TextInput(hint_text="What needs doing?", multiline=False,
                               font_size=sp(16), padding=[dp(12), dp(14)])
        self.entry.bind(on_text_validate=lambda *_: self.add())
        row.add_widget(self.entry)
        row.add_widget(button("Add", GOLD, self.add, NAVY,
                              size_hint_x=None, width=dp(72)))
        root.add_widget(row)

        self.box = BoxLayout(orientation="vertical", spacing=dp(8),
                             size_hint_y=None)
        self.box.bind(minimum_height=self.box.setter("height"))
        scroll = ScrollView()
        scroll.add_widget(self.box)
        root.add_widget(scroll)
        self.refresh()
        return root

    def load(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return []

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f)

    def add(self):
        text = self.entry.text.strip()
        if not text:
            self.summary.text = "Type a task first."
            return
        self.tasks.append({"task": text, "done": False})
        self.entry.text = ""
        self.save()
        self.refresh()

    def toggle(self, i):
        self.tasks[i]["done"] = not self.tasks[i]["done"]
        self.save()
        self.refresh()

    def delete(self, i):
        self.tasks.pop(i)
        self.save()
        self.refresh()

    def refresh(self):
        self.box.clear_widgets()
        done = sum(t["done"] for t in self.tasks)
        self.summary.text = f"{len(self.tasks) - done} pending, {done} done"
        if not self.tasks:
            self.box.add_widget(label("No tasks yet. Add your first one.",
                                      15, MUTED, 60))
        for i, t in enumerate(self.tasks):
            row = BoxLayout(size_hint_y=None, height=dp(56), spacing=dp(4))
            row.add_widget(button(
                "Undo" if t["done"] else "Done", CARD if t["done"] else GOLD,
                lambda i=i: self.toggle(i), WHITE if t["done"] else NAVY,
                size_hint_x=None, width=dp(64)))
            name = label(t["task"], 16, MUTED if t["done"] else WHITE, 56,
                         strikethrough=t["done"], shorten=True,
                         shorten_from="right", padding=[dp(8), 0])
            row.add_widget(name)
            row.add_widget(button("Delete", RED, lambda i=i: self.delete(i),
                                  size_hint_x=None, width=dp(68)))
            self.box.add_widget(row)


if __name__ == "__main__":
    EddyTodoApp().run()
    
