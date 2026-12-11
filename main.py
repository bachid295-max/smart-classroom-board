
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, Line
from kivy.core.window import Window
from kivy.metrics import dp

GREEN = (0.02, 0.24, 0.13, 1)

class Board(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.chalk = (1, 1, 1, 1)
        self.lines = []

        with self.canvas.before:
            Color(*GREEN)
            self.bg = Rectangle(pos=self.pos, size=self.size)

        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            with self.canvas:
                Color(*self.chalk)
                line = Line(points=[touch.x, touch.y], width=dp(3))
            self.lines.append(line)
            touch.ud['line'] = line
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if 'line' in touch.ud:
            touch.ud['line'].points += [touch.x, touch.y]
            return True
        return super().on_touch_move(touch)

    def undo(self):
        if self.lines:
            self.canvas.remove(self.lines.pop())

    def clear(self):
        for line in self.lines:
            self.canvas.remove(line)
        self.lines.clear()

    def eraser(self):
        self.chalk = GREEN

class ClassroomApp(App):
    def build(self):
        root = BoxLayout(orientation='vertical', padding=5, spacing=5)
        board = Board()
        root.add_widget(board)

        bar = BoxLayout(size_hint_y=None, height=dp(60), spacing=4)

        def add(symbol, color, action):
            b = Button(text=symbol, font_size=dp(25),
                       background_normal='', background_color=color)
            b.bind(on_release=lambda x: action())
            bar.add_widget(b)

        add('●', (0.9,0.9,0.9,1), lambda: setattr(board,'chalk',(1,1,1,1)))
        add('●', (1,0.8,0,1), lambda: setattr(board,'chalk',(1,1,0,1)))
        add('●', (0.9,0.1,0.1,1), lambda: setattr(board,'chalk',(1,0,0,1)))
        add('●', (0.1,0.3,1,1), lambda: setattr(board,'chalk',(0,0.5,1,1)))
        add('⌫', (0.4,0.4,0.4,1), board.eraser)
        add('↶', (0.2,0.3,0.4,1), board.undo)
        add('⌧', (0.7,0.1,0.1,1), board.clear)

        root.add_widget(bar)
        return root

if __name__ == '__main__':
    ClassroomApp().run()
              
