"""Grundschwingung + 5. + 7. Oberschwingung = verzerrter Strom (idealer 6-Puls-Gleichrichter)."""
import numpy as np
from manim import *

config.pixel_width, config.pixel_height, config.frame_rate = 1080, 1920, 30
config.frame_width, config.frame_height = 9, 16
config.background_color = "#0B0F14"
AMBER, BLAU, ROT, TEXT = "#FFB020", "#4DA3FF", "#FF5A4F", "#F2F4F7"
A5, A7 = 1 / 5, 1 / 7  # ideale Amplituden 1/n
Text.set_default(font="Inter", color=TEXT)


class Oberschwingungen(Scene):
    def construct(self):
        ax = Axes(x_range=[0, 2 * TAU, PI], y_range=[-1.5, 1.5, 0.5], x_length=7.6, y_length=5,
                  tips=False, axis_config={"color": "#55606E", "include_ticks": False}).shift(UP * 1.0)
        k5, k7 = ValueTracker(0), ValueTracker(0)

        def kurve():
            a, b = k5.get_value(), k7.get_value()
            farbe = interpolate_color(ManimColor(BLAU), ManimColor(ROT), (a + b) / 2)
            return ax.plot(lambda x: np.sin(x) - a * A5 * np.sin(5 * x) - b * A7 * np.sin(7 * x),
                           x_range=[0, 2 * TAU, 0.02], color=farbe, stroke_width=9)

        def zeile(s, c):
            return Text(s, color=c, font_size=44, weight=BOLD).move_to(UP * 5)

        t1, t2, t3 = zeile("Grundschwingung 50 Hz", BLAU), zeile("+ 5. Ordnung, 250 Hz", AMBER), zeile("+ 7. Ordnung, 350 Hz", ROT)
        graph = kurve()
        self.play(Create(ax), FadeIn(t1), run_time=0.5)
        self.play(Create(graph), run_time=0.9)
        self.remove(graph)
        self.add(always_redraw(kurve))
        self.play(k5.animate.set_value(1), FadeOut(t1), FadeIn(t2), run_time=0.9)
        self.play(k7.animate.set_value(1), FadeOut(t2), FadeIn(t3), run_time=0.9)
        thd = np.hypot(A5, A7) * 100
        formel = MathTex(r"\mathrm{THD}_I=\frac{\sqrt{I_5^2+I_7^2}}{I_1}\approx %s\,\%%" % f"{thd:.1f}".replace(".", "{,}"),
                         color=TEXT, font_size=58).move_to(DOWN * 3.3)
        fuss = Text("Modell: idealer 6-Puls-Gleichrichter, nur 5. und 7. Ordnung", font_size=22,
                    color="#98A3B3").move_to(DOWN * 4.8)
        self.play(Write(formel), FadeIn(fuss), run_time=1.0)
        self.wait(1.3)
