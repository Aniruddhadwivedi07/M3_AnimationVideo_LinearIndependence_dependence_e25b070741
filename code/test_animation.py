"""
Minimal Manim test animation.
Tests:
  - NumberPlane (coordinate grid)
  - Two Vector arrows
  - MathTex equation rendering (requires latex + dvisvgm)
  - Smooth animations
Render with:
  manim -pql test_animation.py ManimTest
"""

from manim import *


class ManimTest(Scene):
    def construct(self):
        # ── Background colour ──────────────────────────────────────
        self.camera.background_color = "#0D1117"

        # ── Title ─────────────────────────────────────────────────
        title = Text("Linear Independence – Environment Test", font_size=36)
        title.set_color(WHITE)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title), run_time=1.2)
        self.wait(0.3)

        # ── Coordinate plane ──────────────────────────────────────
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-3.5, 3.5, 1],
            background_line_style={
                "stroke_color": "#2A3A4A",
                "stroke_width": 1,
                "stroke_opacity": 0.8,
            },
            axis_config={"stroke_color": "#4A6A8A", "stroke_width": 2},
        )
        plane.scale(0.85)
        plane.shift(DOWN * 0.3)
        self.play(Create(plane), run_time=1.5)

        # ── Vector 1: v1 = [2, 1] ─────────────────────────────────
        v1_color = "#00D2FF"  # cyan
        v1 = Arrow(
            start=plane.c2p(0, 0),
            end=plane.c2p(2, 1),
            buff=0,
            color=v1_color,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.15,
        )
        v1_label = MathTex(r"\mathbf{v}_1 = \begin{bmatrix}2\\1\end{bmatrix}",
                           font_size=32, color=v1_color)
        v1_label.next_to(plane.c2p(2, 1), UR, buff=0.15)

        # ── Vector 2: v2 = [-1, 2] ────────────────────────────────
        v2_color = "#FFAA00"  # amber
        v2 = Arrow(
            start=plane.c2p(0, 0),
            end=plane.c2p(-1, 2),
            buff=0,
            color=v2_color,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.15,
        )
        v2_label = MathTex(r"\mathbf{v}_2 = \begin{bmatrix}-1\\2\end{bmatrix}",
                           font_size=32, color=v2_color)
        v2_label.next_to(plane.c2p(-1, 2), UL, buff=0.15)

        self.play(GrowArrow(v1), Write(v1_label), run_time=1.0)
        self.play(GrowArrow(v2), Write(v2_label), run_time=1.0)
        self.wait(0.4)

        # ── MathTex equation ──────────────────────────────────────
        eq = MathTex(
            r"c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 = \mathbf{0}",
            r"\;\Rightarrow\;",
            r"c_1 = c_2 = 0",
            font_size=38,
        )
        eq[0].set_color(WHITE)
        eq[1].set_color("#888888")
        eq[2].set_color("#00E676")  # green – trivial solution
        eq.to_edge(DOWN, buff=0.5)

        self.play(Write(eq), run_time=1.5)
        self.wait(0.5)

        # ── Independence label ────────────────────────────────────
        result = Text("Linearly Independent ✓", font_size=30, color="#00E676")
        result.next_to(eq, UP, buff=0.3)
        self.play(FadeIn(result, shift=UP * 0.2))
        self.wait(1.5)

        # ── Fade out ──────────────────────────────────────────────
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
        self.wait(0.3)
