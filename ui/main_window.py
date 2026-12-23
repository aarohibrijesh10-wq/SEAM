
import math

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.graphics import (
    Color, Rectangle, Line, Ellipse, RoundedRectangle
)
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


# -----------------------------------------
# SEAM COLOUR PALETTE
# -----------------------------------------

BG = (0.006, 0.014, 0.032, 1)
CYAN = (0.0, 0.82, 1.0, 1)
BLUE = (0.0, 0.38, 0.85, 1)
WHITE = (0.78, 0.94, 1.0, 1)
MUTED = (0.30, 0.55, 0.70, 1)
PANEL = (0.015, 0.045, 0.075, 0.82)


# -----------------------------------------
# HOLOGRAPHIC BACKGROUND
# -----------------------------------------

class HolographicBackground(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas.before:
            Color(*BG)
            self.bg = Rectangle(pos=self.pos, size=self.size)

            Color(0.0, 0.35, 0.65, 0.10)
            self.grid = []

            for x in range(0, 1600, 60):
                self.grid.append(
                    Line(points=[x, 0, x, 1000], width=0.5)
                )

            for y in range(0, 1000, 60):
                self.grid.append(
                    Line(points=[0, y, 1600, y], width=0.5)
                )

        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size


# -----------------------------------------
# TRANSLUCENT HOLOGRAPHIC PANEL
# -----------------------------------------

class HoloPanel(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas.before:
            Color(*PANEL)
            self.panel_bg = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(12)]
            )

            Color(0.0, 0.65, 1.0, 0.38)
            self.border = Line(
                rounded_rectangle=(
                    self.x, self.y,
                    self.width, self.height,
                    dp(12)
                ),
                width=1
            )

        self.bind(pos=self.update_panel, size=self.update_panel)

    def update_panel(self, *args):
        self.panel_bg.pos = self.pos
        self.panel_bg.size = self.size

        self.border.rounded_rectangle = (
            self.x, self.y,
            self.width, self.height,
            dp(12)
        )


# -----------------------------------------
# ANIMATED HOLOGRAPHIC CORE
# -----------------------------------------

class HologramCore(Widget):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.angle = 0
        self.pulse = 0

        with self.canvas:
            # Outer holographic rings
            self.ring_colors = []

            for opacity in (0.25, 0.55, 0.30, 0.65):
                colour = Color(0.0, 0.75, 1.0, opacity)
                self.ring_colors.append(colour)

            self.rings = [
                Line(circle=(0, 0, 100), width=1.2),
                Line(circle=(0, 0, 85), width=1.0),
                Line(circle=(0, 0, 65), width=1.0),
                Line(circle=(0, 0, 43), width=1.5),
            ]

            # Central glowing sphere
            Color(0.0, 0.55, 1.0, 0.10)
            self.core_glow = Ellipse(size=(100, 100))

            Color(0.0, 0.85, 1.0, 0.75)
            self.core_border = Line(circle=(0, 0, 35), width=1.5)

            # Rotating radial lines
            Color(0.0, 0.75, 1.0, 0.35)
            self.spokes = [
                Line(points=[0, 0, 0, 0], width=0.8)
                for _ in range(12)
            ]

            # Orbital particles
            Color(0.2, 0.9, 1.0, 1)
            self.particles = [
                Ellipse(size=(dp(5), dp(5)))
                for _ in range(8)
            ]

            # Scanning ring
            Color(0.0, 0.85, 1.0, 0.65)
            self.scan_ring = Line(circle=(0, 0, 100), width=2)

        self.bind(pos=self.update_graphics, size=self.update_graphics)

        Clock.schedule_interval(self.animate, 1 / 30)

    def update_graphics(self, *args):
        cx = self.center_x
        cy = self.center_y

        radius = min(self.width, self.height) * 0.40

        self.rings[0].circle = (cx, cy, radius)
        self.rings[1].circle = (cx, cy, radius * 0.83)
        self.rings[2].circle = (cx, cy, radius * 0.64)
        self.rings[3].circle = (cx, cy, radius * 0.42)

        self.core_glow.pos = (
            cx - radius * 0.30,
            cy - radius * 0.30
        )
        self.core_glow.size = (
            radius * 0.60,
            radius * 0.60
        )

        self.core_border.circle = (
            cx, cy, radius * 0.30
        )

        self.scan_ring.circle = (
            cx, cy, radius * 0.95
        )

        self.draw_particles()

    def draw_particles(self):
        cx = self.center_x
        cy = self.center_y

        radius = min(self.width, self.height) * 0.40

        for i, particle in enumerate(self.particles):
            angle = math.radians(
                self.angle * (1 if i % 2 == 0 else -1)
                + i * 45
            )

            orbit = radius * (0.65 + (i % 3) * 0.12)

            x = cx + math.cos(angle) * orbit
            y = cy + math.sin(angle) * orbit

            particle.pos = (x - dp(2.5), y - dp(2.5))

    def animate(self, dt):
        self.angle = (self.angle + 18 * dt) % 360
        self.pulse += dt * 2

        radius = min(self.width, self.height) * 0.40

        # Subtle breathing effect
        pulse_value = 0.75 + 0.25 * math.sin(self.pulse)

        self.core_border.width = 1.2 + pulse_value

        self.ring_colors[0].a = 0.18 + pulse_value * 0.12
        self.ring_colors[1].a = 0.35 + pulse_value * 0.20

        # Animate scanning arc
        self.scan_ring.circle = (
            self.center_x,
            self.center_y,
            radius * 0.95,
            self.angle,
            100
        )

        # Rotate radial lines
        for i, spoke in enumerate(self.spokes):
            angle = math.radians(self.angle + i * 30)

            inner = radius * 0.30
            outer = radius * 0.88

            spoke.points = [
                self.center_x + math.cos(angle) * inner,
                self.center_y + math.sin(angle) * inner,
                self.center_x + math.cos(angle) * outer,
                self.center_y + math.sin(angle) * outer,
            ]

        self.draw_particles()


# -----------------------------------------
# NAVIGATION RAIL
# -----------------------------------------

class NavigationRail(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(
            orientation="vertical",
            spacing=dp(14),
            padding=dp(8),
            **kwargs
        )

        logo = Label(
            text="[b]S[/b]",
            markup=True,
            color=CYAN,
            font_size="32sp",
            size_hint_y=None,
            height=dp(65)
        )
        self.add_widget(logo)

        items = [
            ("⌂", "Home"),
            ("◈", "Research"),
            ("◎", "Vision"),
            ("♫", "Voice"),
            ("◇", "Memory"),
            ("⚙", "Settings"),
        ]

        for symbol, name in items:
            button = Button(
                text=symbol,
                font_size="23sp",
                color=CYAN,
                background_normal="",
                background_color=(0.0, 0.25, 0.4, 0.25),
                size_hint_y=None,
                height=dp(52)
                )
            self.add_widget(button)


# -----------------------------------------
# MAIN INTERFACE
# -----------------------------------------

class SEAMInterface(HolographicBackground):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.build_interface()

    def build_interface(self):

        # Navigation rail
        self.navigation = NavigationRail(
            size_hint=(0.14, 0.68),
            pos_hint={"x": 0.02, "top": 0.86}
        )
        self.add_widget(self.navigation)

        # Top header
        header = HoloPanel(
            size_hint=(0.95, 0.085),
            pos_hint={"x": 0.025, "top": 0.98}
        )

        header.add_widget(Label(
            text="[b]S E A M[/b]   /   PERSONAL AI ENVIRONMENT",
            markup=True,
            color=WHITE,
            font_size="17sp",
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        ))

        header.add_widget(Label(
            text="[color=00E5FF]● SYSTEM ONLINE[/color]",
            markup=True,
            color=CYAN,
            font_size="11sp",
            size_hint=(0.25, 1),
            pos_hint={"right": 0.99}
        ))

        self.add_widget(header)

        # Main holographic core
        self.hologram = HologramCore(
            size_hint=(0.60, 0.65),
            pos_hint={"center_x": 0.49, "center_y": 0.51}
        )
        self.add_widget(self.hologram)

        # Core title
        self.add_widget(Label(
            text="[b]SEAM CORE[/b]",
            markup=True,
            color=CYAN,
            font_size="18sp",
            size_hint=(0.3, 0.05),
            pos_hint={"center_x": 0.49, "center_y": 0.19}
        ))

        self.add_widget(Label(
            text="INTELLIGENCE   •   MEMORY   •   AWARENESS",
            color=MUTED,
            font_size="10sp",
            size_hint=(0.4, 0.04),
            pos_hint={"center_x": 0.49, "center_y": 0.15}
        ))

        # Right information panel
        self.create_information_panel()

        # Bottom command interface
        self.create_command_bar()

    def create_information_panel(self):

        panel = HoloPanel(
            size_hint=(0.17, 0.48),
            pos_hint={"right": 0.98, "center_y": 0.48}
        )

        information = [
            ("SYSTEM", "ONLINE"),
            ("AI ENGINE", "QWEN 2.5"),
            ("MEMORY", "READY"),
            ("VOICE", "STANDBY"),
            ("VISION", "STANDBY"),
            ("TOOLS", "READY"),
        ]

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )

        for title, value in information:
            layout.add_widget(Label(
                text=f"[color=4D8BA8]{title}[/color]\n"
                     f"[b][color=00DFFF]{value}[/color][/b]",
                markup=True,
                font_size="11sp",
                halign="left"
            ))

        panel.add_widget(layout)
        self.add_widget(panel)

    def create_command_bar(self):

        panel = HoloPanel(
            size_hint=(0.62, 0.09),
            pos_hint={"center_x": 0.51, "y": 0.025}
        )

        layout = BoxLayout(
            orientation="horizontal",
            padding=dp(10),
            spacing=dp(10)
        )

        self.message_input = TextInput(
            hint_text="Communicate with SEAM...",
            multiline=False,
            font_size="15sp",
            foreground_color=WHITE,
            hint_text_color=MUTED,
            cursor_color=CYAN,
            background_normal="",
            background_active="",
            background_color=(0.01, 0.025, 0.05, 0.9),
            padding=dp(12)
        )

        self.message_input.bind(on_text_validate=self.send_message)

        send_button = Button(
            text="TRANSMIT",
            size_hint_x=None,
            width=dp(115),
            background_normal="",
            background_color=(0.0, 0.35, 0.58, 1),
            color=WHITE,
            bold=True
        )

        send_button.bind(on_release=self.send_message)

        layout.add_widget(self.message_input)
        layout.add_widget(send_button)

        panel.add_widget(layout)
        self.add_widget(panel)

    def send_message(self, instance):

        message = self.message_input.text.strip()

        if not message:
            return

        print("SEAM received:", message)
        self.message_input.text = ""


# -----------------------------------------
# APPLICATION
# -----------------------------------------

class SEAMApp(App):

    title = "SEAM - Personal AI System"

    def build(self):
        Window.size = (1280, 800)
        Window.minimum_width = 950
        Window.minimum_height = 600
        Window.clearcolor = BG

        return SEAMInterface()


if __name__ == "__main__":
    SEAMApp().run()
