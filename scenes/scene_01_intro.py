"""
Scene 1: Hook / Context — Introduction to Linear Independence
College-level Linear Algebra Visual Animation
Synchronized with external voiceover: audio/scene_01.mp3 (24.32s).
"""

import sys
import os
from pathlib import Path

# Add project root and code root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from manim import *
from config.theme import (
    BG_COLOR,
    GRID_COLOR,
    AXIS_COLOR,
    TEXT_COLOR,
    SUBTEXT_COLOR,
    COLOR_V1,
    COLOR_V2,
    COLOR_V3,
    COLOR_HIGHLIGHT,
    COLOR_MUTED,
    FONT_TITLE,
    FONT_SUBTITLE,
    FONT_MATH,
    FONT_LABEL,
    get_base_plane,
    create_vector_arrow,
)


class Scene01Intro(Scene):
    """
    Synchronized Timeline with audio/scene_01.mp3 (Total Duration: ~24.32 seconds):
    - 00:00–00:04.6 (4.6s): "Imagine having two vectors and then introducing a third."
    - 00:04.6–00:09.5 (4.9s): "But what if this third vector can already be created by combining the first two?"
    - 00:09.5–00:14.5 (5.0s): "Does it actually contribute anything new?"
    - 00:14.5–00:24.3 (9.8s): "This question leads us to a fundamental concept... linear independence and dependence."
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # -------------------------------------------------------------
        # Audio Integration Setup
        # Checks for audio file at standard locations: audio/scene_01.mp3
        # -------------------------------------------------------------
        audio_paths = [
            Path("audio/scene_01.mp3"),
            Path("../audio/scene_01.mp3"),
            Path("code/audio/scene_01.mp3"),
            Path("media/audio/Scene_01.mp3"),
            Path("../media/audio/Scene_01.mp3"),
            Path("code/media/audio/Scene_01.mp3"),
        ]
        audio_file = None
        for p in audio_paths:
            if p.is_file():
                audio_file = str(p)
                break

        if audio_file:
            self.add_sound(audio_file)

        # =========================================================================
        # SEGMENT 1 (00:00 - 00:04.6 | 4.6s)
        # Narration: "Imagine having two vectors and then introducing a third."
        # =========================================================================
        # Coordinate Plane positioned cleanly on the left side
        plane = get_base_plane(x_range=[-1.0, 4.2, 1], y_range=[-1.0, 3.4, 1])
        plane.scale(0.88)
        plane.shift(LEFT * 1.5 + DOWN * 0.2)

        origin_dot = Dot(plane.c2p(0, 0), radius=0.06, color=SUBTEXT_COLOR)
        origin_label = MathTex("(0,0)", font_size=FONT_LABEL - 4, color=SUBTEXT_COLOR)
        origin_label.next_to(origin_dot, DL, buff=0.12)

        # Vector v1 = (2, 0) - Primary colour (#45C9E8)
        v1_coords = [2, 0]
        v1_arrow = create_vector_arrow(plane, v1_coords, COLOR_V1)
        v1_label = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}", font_size=28, color=COLOR_V1)
        v1_label.next_to(plane.c2p(2, 0), DOWN + RIGHT, buff=0.15)

        # Vector v2 = (0, 2) - Secondary colour (#F4B942)
        v2_coords = [0, 2]
        v2_arrow = create_vector_arrow(plane, v2_coords, COLOR_V2)
        v2_label = MathTex(r"\mathbf{v}_2 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}", font_size=28, color=COLOR_V2)
        v2_label.next_to(plane.c2p(0, 2), UP + LEFT, buff=0.15)

        # Coordinate axes annotations
        x_label = MathTex("x", font_size=22, color=SUBTEXT_COLOR).next_to(plane.c2p(4.0, 0), RIGHT, buff=0.1)
        y_label = MathTex("y", font_size=22, color=SUBTEXT_COLOR).next_to(plane.c2p(0, 3.2), UP, buff=0.1)

        # Segment 1 Animations (Duration: 1.1 + 0.9 + 0.9 + 1.7 = 4.6s)
        self.play(
            Create(plane),
            FadeIn(origin_dot),
            FadeIn(origin_label),
            FadeIn(x_label),
            FadeIn(y_label),
            run_time=1.1
        )
        self.play(
            GrowArrow(v1_arrow),
            FadeIn(v1_label, shift=RIGHT * 0.2),
            run_time=0.9
        )
        self.play(
            GrowArrow(v2_arrow),
            FadeIn(v2_label, shift=UP * 0.2),
            run_time=0.9
        )
        self.wait(1.7)  # Reaches exactly 00:04.6 (silence boundary)

        # =========================================================================
        # SEGMENT 2 (00:04.6 - 00:09.5 | 4.9s)
        # Narration: "But what if this third vector can already be created by combining the first two?"
        # =========================================================================
        # Vector v3 = (2, 2) - Distinct Accent colour (#F07878)
        v3_coords = [2, 2]
        v3_arrow = create_vector_arrow(plane, v3_coords, COLOR_V3)
        v3_label = MathTex(r"\mathbf{v}_3 = \begin{bmatrix} 2 \\ 2 \end{bmatrix}", font_size=28, color=COLOR_V3)
        v3_label.next_to(plane.c2p(2, 2), UR, buff=0.18)

        # Endpoint highlight pulse
        endpoint_dot = Dot(plane.c2p(2, 2), radius=0.09, color=COLOR_V3)
        endpoint_glow = Circle(radius=0.25, color=COLOR_V3, stroke_width=2).move_to(plane.c2p(2, 2))

        # Right-side context badge
        right_panel_x = 3.8
        badge_text = Text("Two Given Vectors + A Third", font_size=20, color=SUBTEXT_COLOR)
        badge_text.move_to(RIGHT * right_panel_x + UP * 2.2)

        set_tex = MathTex(
            r"S = \{ \mathbf{v}_1, \, \mathbf{v}_2, \, \mathbf{v}_3 \}",
            font_size=30,
            color=TEXT_COLOR
        )
        set_tex.next_to(badge_text, DOWN, buff=0.25)

        # Segment 2 Animations (Duration: 1.0 + 0.8 + 1.0 + 2.1 = 4.9s)
        self.play(
            GrowArrow(v3_arrow),
            FadeIn(v3_label, shift=UR * 0.2),
            run_time=1.0
        )
        self.play(
            FadeIn(badge_text),
            FadeIn(set_tex),
            run_time=0.8
        )
        self.play(
            FadeIn(endpoint_dot),
            Create(endpoint_glow),
            endpoint_glow.animate.scale(1.4).set_stroke(opacity=0),
            run_time=1.0
        )
        self.remove(endpoint_glow)
        self.wait(2.1)  # Reaches exactly 00:09.5 (silence boundary)

        # =========================================================================
        # SEGMENT 3 (00:09.5 - 00:14.5 | 5.0s)
        # Narration: "Does it actually contribute anything new?"
        # =========================================================================
        # Head-to-tail addition: copy v2 to the endpoint of v1
        v2_tail = Arrow(
            start=plane.c2p(2, 0),
            end=plane.c2p(2, 2),
            buff=0,
            color=COLOR_V2,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.18,
        )
        v2_tail_label = MathTex(r"+\,\mathbf{v}_2", font_size=24, color=COLOR_V2)
        v2_tail_label.next_to(v2_tail, RIGHT, buff=0.15)

        # Dashed projection lines showing grid alignment
        proj_h = DashedLine(plane.c2p(0, 2), plane.c2p(2, 2), color=COLOR_MUTED, stroke_width=1.5, dash_length=0.08)
        proj_v = DashedLine(plane.c2p(2, 0), plane.c2p(2, 2), color=COLOR_MUTED, stroke_width=1.5, dash_length=0.08)

        # Vector addition equation on the right side
        eq_addition = MathTex(
            r"\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2",
            font_size=32
        )
        eq_addition[0][0:2].set_color(COLOR_V3)      # v3
        eq_addition[0][2].set_color(TEXT_COLOR)     # =
        eq_addition[0][3:5].set_color(COLOR_V1)      # v1
        eq_addition[0][5].set_color(TEXT_COLOR)     # +
        eq_addition[0][6:8].set_color(COLOR_V2)      # v2
        eq_addition.next_to(set_tex, DOWN, buff=0.45)

        redundant_callout = Text(
            "Already reachable by combination",
            font_size=18,
            color=COLOR_HIGHLIGHT
        )
        redundant_callout.next_to(eq_addition, DOWN, buff=0.25)

        # Segment 3 Animations (Duration: 0.7 + 1.2 + 1.2 + 0.6 + 1.3 = 5.0s)
        self.play(
            Create(proj_h),
            Create(proj_v),
            run_time=0.7
        )
        self.play(
            TransformFromCopy(v2_arrow, v2_tail),
            FadeIn(v2_tail_label),
            run_time=1.2
        )
        self.play(
            Write(eq_addition),
            run_time=1.2
        )
        self.play(
            FadeIn(redundant_callout, shift=UP * 0.1),
            run_time=0.6
        )
        self.wait(1.3)  # Reaches exactly 00:14.5 (silence boundary)

        # =========================================================================
        # SEGMENT 4 (00:14.5 - 00:24.3 | 9.8s)
        # Narration: "This question leads us to a fundamental concept in linear algebra:
        #             linear independence and linear dependence. Let's understand it
        #             through geometry, algebra, and a complete mathematical example."
        # =========================================================================
        # Hold construction briefly (0.8s)
        self.wait(0.8)

        # Transition: smoothly fade out coordinate construction
        construction_group = VGroup(
            plane,
            origin_dot,
            origin_label,
            x_label,
            y_label,
            v1_arrow,
            v1_label,
            v2_arrow,
            v2_label,
            v3_arrow,
            v3_label,
            endpoint_dot,
            v2_tail,
            v2_tail_label,
            proj_h,
            proj_v,
            badge_text,
            set_tex,
            eq_addition,
            redundant_callout
        )

        self.play(FadeOut(construction_group), run_time=1.0)

        # Title Card: Academic, clean typography
        title_line1 = Text("LINEAR INDEPENDENCE", font_size=FONT_TITLE, weight=BOLD, color=TEXT_COLOR)
        title_line2 = Text("AND DEPENDENCE", font_size=FONT_TITLE, weight=BOLD, color=COLOR_V1)
        title_card = VGroup(title_line1, title_line2).arrange(DOWN, buff=0.25).center()

        subtitle = Text(
            "Geometry  •  Algebra  •  Complete Examples",
            font_size=FONT_SUBTITLE - 4,
            color=COLOR_HIGHLIGHT
        )
        subtitle.next_to(title_card, DOWN, buff=0.45)

        # Segment 4 Animations (Duration: 0.8 hold + 1.0 fadeout + 1.5 title + 0.9 subtitle + 5.6 hold = 9.8s)
        self.play(
            Write(title_line1),
            Write(title_line2),
            run_time=1.5
        )
        self.play(
            FadeIn(subtitle, shift=UP * 0.2),
            run_time=0.9
        )
        # Hold on transition-ready frame until end of audio
        self.wait(5.6)  # Reaches exactly 00:24.32
