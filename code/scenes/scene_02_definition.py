"""
Scene 2: Understanding the Definition — The Homogeneous Vector Equation
College-level Linear Algebra Visual Animation
Synchronized with external voiceover: audio/scene_02.mp3 (52.08s).
Following the exact Master Timeline and visual identity.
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
)


class Scene02Definition(Scene):
    """
    Synchronized Timeline with audio/scene_02.mp3 (Total Duration: 52.08s):
    - 00:00–00:13.0 (13.0s): General Equation c1*v1 + c2*v2 + ... + cn*vn = 0, scalars & vectors.
    - 00:13.0–00:26.5 (13.5s): Explain coefficients, linear combination, zero vector.
    - 00:26.5–00:38.0 (11.5s): The Trivial Solution (c1=c2=...=cn=0 always satisfies the equation).
    - 00:38.0–00:52.3 (14.3s): Dual split-screen definitions: Linearly Independent vs. Linearly Dependent.
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # -------------------------------------------------------------
        # Audio Integration Setup
        # Checks for audio file at standard locations: audio/scene_02.mp3
        # -------------------------------------------------------------
        audio_paths = [
            Path("audio/scene_02.mp3"),
            Path("../audio/scene_02.mp3"),
            Path("code/audio/scene_02.mp3"),
            Path("media/audio/Scene_02.mp3"),
            Path("../media/audio/Scene_02.mp3"),
            Path("code/media/audio/Scene_02.mp3"),
        ]
        audio_file = None
        for p in audio_paths:
            if p.is_file():
                audio_file = str(p)
                break

        if audio_file:
            self.add_sound(audio_file)

        # =========================================================================
        # SEGMENT 1 (00:00 - 00:13.0 | 13.0s)
        # Narration: "To understand these concepts mathematically, let's begin with
        #             a general equation. A linear combination is formed by multiplying
        #             vectors by scalar numbers and then adding the results."
        # =========================================================================
        # Top Header Banner
        header = Text("THE HOMOGENEOUS VECTOR EQUATION", font_size=24, weight=BOLD, color=SUBTEXT_COLOR)
        header.to_edge(UP, buff=0.45)
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=1.0)

        # Central Homogeneous Equation
        # c1 v1 + c2 v2 + ... + cn vn = 0
        eq_homogeneous = MathTex(
            r"c_1", r"\mathbf{v}_1", r"+",
            r"c_2", r"\mathbf{v}_2", r"+",
            r"\dots", r"+",
            r"c_n", r"\mathbf{v}_n",
            r"=", r"\mathbf{0}",
            font_size=42
        )
        eq_homogeneous.move_to(UP * 1.5)

        # Apply distinct color coding:
        # Scalars ci in Warm Amber (COLOR_V2), Vectors vi in Cyan (COLOR_V1), 0 in Emerald (COLOR_HIGHLIGHT)
        eq_homogeneous[0].set_color(COLOR_V2)   # c1
        eq_homogeneous[1].set_color(COLOR_V1)   # v1
        eq_homogeneous[3].set_color(COLOR_V2)   # c2
        eq_homogeneous[4].set_color(COLOR_V1)   # v2
        eq_homogeneous[8].set_color(COLOR_V2)   # cn
        eq_homogeneous[9].set_color(COLOR_V1)   # vn
        eq_homogeneous[11].set_color(COLOR_HIGHLIGHT) # 0

        self.play(Write(eq_homogeneous), run_time=2.2)

        # Concept Card: What is a Linear Combination?
        card_bg = RoundedRectangle(
            corner_radius=0.15,
            width=7.8,
            height=2.0,
            fill_color="#121824",
            fill_opacity=0.85,
            stroke_color=AXIS_COLOR,
            stroke_width=1.5
        ).move_to(DOWN * 0.8)

        card_title = Text("Linear Combination", font_size=22, weight=BOLD, color=COLOR_HIGHLIGHT)
        card_desc1 = Text("1. Scalar Scaling: Multiply each vector by a scalar ci", font_size=18, color=TEXT_COLOR)
        card_desc2 = Text("2. Vector Addition: Add all scaled vectors together", font_size=18, color=TEXT_COLOR)

        card_content = VGroup(card_title, card_desc1, card_desc2).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        card_content.move_to(card_bg)
        concept_card = VGroup(card_bg, card_content)

        # Legend pill: Scalars vs Vectors
        legend_scalars = MathTex(r"c_1, c_2, \dots, c_n \in \mathbb{R} \text{ (Scalars)}", font_size=22, color=COLOR_V2)
        legend_vectors = MathTex(r"\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n \in \mathbb{R}^d \text{ (Vectors)}", font_size=22, color=COLOR_V1)
        legend_group = VGroup(legend_scalars, legend_vectors).arrange(RIGHT, buff=0.8).next_to(concept_card, DOWN, buff=0.35)

        self.play(
            FadeIn(concept_card, shift=UP * 0.2),
            FadeIn(legend_group, shift=UP * 0.2),
            run_time=1.6
        )
        self.wait(8.2)  # Reaches exactly 00:13.0 (audio sentence boundary)

        # =========================================================================
        # SEGMENT 2 (00:13.0 - 00:26.5 | 13.5s)
        # Narration: "We represent this using coefficients c one, c two, and so on,
        #             multiplied by their corresponding vectors. Our goal is to find
        #             when this combination equals the zero vector."
        # =========================================================================
        # Highlight coefficients with gentle pulse
        scalars_group = VGroup(eq_homogeneous[0], eq_homogeneous[3], eq_homogeneous[8])
        vectors_group = VGroup(eq_homogeneous[1], eq_homogeneous[4], eq_homogeneous[9])

        self.play(
            Indicate(scalars_group, color=COLOR_V2, scale_factor=1.2),
            run_time=1.4
        )

        # Brace under the LHS: Linear Combination
        lhs_terms = VGroup(*eq_homogeneous[0:10])
        brace_lhs = Brace(lhs_terms, DOWN, buff=0.15, color=COLOR_V1)
        brace_label = brace_lhs.get_text("Linear Combination of Vectors").scale(0.6).set_color(COLOR_V1)

        # Transform the lower card to explain the Goal: Equaling the Zero Vector
        goal_title = Text("The Fundamental Investigation", font_size=22, weight=BOLD, color=COLOR_HIGHLIGHT)
        goal_desc1 = Text("Which choices of scalars c1, c2, ... cn force the entire sum to collapse?", font_size=18, color=TEXT_COLOR)
        goal_desc2 = Text("Goal: Solve for the coefficients that yield the Zero Vector 0", font_size=18, color=SUBTEXT_COLOR)

        goal_content = VGroup(goal_title, goal_desc1, goal_desc2).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        goal_content.move_to(card_bg)

        # Pulse on Zero Vector
        zero_term = eq_homogeneous[11]
        zero_box = SurroundingRectangle(zero_term, color=COLOR_HIGHLIGHT, buff=0.12, stroke_width=2)
        zero_label = MathTex(r"\mathbf{0} = \begin{bmatrix} 0 \\ \vdots \\ 0 \end{bmatrix}", font_size=24, color=COLOR_HIGHLIGHT)
        zero_label.next_to(zero_box, RIGHT, buff=0.35)

        self.play(
            Create(brace_lhs),
            Write(brace_label),
            Transform(card_content, goal_content),
            run_time=1.8
        )
        self.play(
            Create(zero_box),
            FadeIn(zero_label, shift=RIGHT * 0.2),
            run_time=1.4
        )
        self.wait(8.9)  # Reaches exactly 00:26.5 (audio sentence boundary)

        # =========================================================================
        # SEGMENT 3 (00:26.5 - 00:38.0 | 11.5s)
        # Narration: "Notice that setting every coefficient to zero always gives us a
        #             solution. This is called the trivial solution. It exists for
        #             every set of vectors."
        # =========================================================================
        # Fade out temporary elements (braces, zero label, lower card)
        self.play(
            FadeOut(brace_lhs),
            FadeOut(brace_label),
            FadeOut(zero_box),
            FadeOut(zero_label),
            FadeOut(concept_card),
            FadeOut(legend_group),
            run_time=1.0
        )

        # Trivial Solution Substitution
        # 0*v1 + 0*v2 + ... + 0*vn = 0
        eq_trivial = MathTex(
            r"0", r"\mathbf{v}_1", r"+",
            r"0", r"\mathbf{v}_2", r"+",
            r"\dots", r"+",
            r"0", r"\mathbf{v}_n",
            r"=", r"\mathbf{0}",
            font_size=42
        )
        eq_trivial.move_to(UP * 1.5)
        eq_trivial[0].set_color(COLOR_HIGHLIGHT)  # 0
        eq_trivial[1].set_color(COLOR_V1)         # v1
        eq_trivial[3].set_color(COLOR_HIGHLIGHT)  # 0
        eq_trivial[4].set_color(COLOR_V1)         # v2
        eq_trivial[8].set_color(COLOR_HIGHLIGHT)  # 0
        eq_trivial[9].set_color(COLOR_V1)         # vn
        eq_trivial[11].set_color(COLOR_HIGHLIGHT) # 0

        # Trivial Solution Banner
        trivial_badge = RoundedRectangle(
            corner_radius=0.15,
            width=8.6,
            height=2.2,
            fill_color="#0F1F17",
            fill_opacity=0.9,
            stroke_color=COLOR_HIGHLIGHT,
            stroke_width=2.0
        ).move_to(DOWN * 0.8)

        trivial_title = Text("THE TRIVIAL SOLUTION", font_size=24, weight=BOLD, color=COLOR_HIGHLIGHT)
        trivial_eq = MathTex(r"c_1 = c_2 = \dots = c_n = 0", font_size=32, color=TEXT_COLOR)
        trivial_note = Text("ALWAYS satisfies the equation for EVERY set of vectors.", font_size=18, color=SUBTEXT_COLOR)

        trivial_group = VGroup(trivial_title, trivial_eq, trivial_note).arrange(DOWN, buff=0.18).move_to(trivial_badge)
        trivial_panel = VGroup(trivial_badge, trivial_group)

        self.play(
            TransformMatchingTex(eq_homogeneous, eq_trivial),
            run_time=1.4
        )
        self.play(
            FadeIn(trivial_panel, shift=UP * 0.2),
            run_time=1.4
        )
        self.wait(7.7)  # Reaches exactly 00:38.0 (audio sentence boundary)

        # =========================================================================
        # SEGMENT 4 (00:38.0 - 00:52.3 | 14.3s)
        # Narration: "If this is the only possible solution, the vectors are
        #             linearly independent. But if another solution exists, where
        #             at least one coefficient is nonzero, the vectors are linearly dependent."
        # =========================================================================
        # Fade out trivial panel and equation to set up the balanced dual-definition comparison
        self.play(
            FadeOut(eq_trivial),
            FadeOut(trivial_panel),
            run_time=0.9
        )

        # Update top header
        def_header = Text("THE FORMAL CRITERIA", font_size=24, weight=BOLD, color=TEXT_COLOR)
        def_header.to_edge(UP, buff=0.45)
        self.play(Transform(header, def_header), run_time=0.6)

        # Vertical Divider
        divider = DashedLine(UP * 2.2, DOWN * 3.0, color=AXIS_COLOR, stroke_width=2, dash_length=0.1)

        # ----------------- LEFT PANEL: LINEARLY INDEPENDENT -----------------
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.6,
            height=4.6,
            fill_color="#0D1E26",
            fill_opacity=0.85,
            stroke_color=COLOR_V1,
            stroke_width=2.0
        ).move_to(LEFT * 3.3 + DOWN * 0.4)

        li_title = Text("LINEARLY INDEPENDENT", font_size=20, weight=BOLD, color=COLOR_V1)
        li_condition = MathTex(r"\text{\textbf{ONLY}} \text{ the trivial solution:}", font_size=22, color=TEXT_COLOR)
        li_condition[0][0:4].set_color(COLOR_HIGHLIGHT)  # Highlight "ONLY"
        li_math = MathTex(r"c_1 = c_2 = \dots = c_n = 0", font_size=26, color=COLOR_HIGHLIGHT)
        li_desc = Text("No vector can be built\nfrom any combination\nof the other vectors.", font_size=16, color=SUBTEXT_COLOR, line_spacing=1.2)
        li_status = Text("Full Dimensionality ✓", font_size=18, weight=BOLD, color=COLOR_HIGHLIGHT)

        li_content = VGroup(li_title, li_condition, li_math, li_desc, li_status).arrange(DOWN, buff=0.24).move_to(left_box)
        left_panel = VGroup(left_box, li_content)

        # ----------------- RIGHT PANEL: LINEARLY DEPENDENT -----------------
        right_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.6,
            height=4.6,
            fill_color="#241318",
            fill_opacity=0.85,
            stroke_color=COLOR_V3,
            stroke_width=2.0
        ).move_to(RIGHT * 3.3 + DOWN * 0.4)

        ld_title = Text("LINEARLY DEPENDENT", font_size=20, weight=BOLD, color=COLOR_V3)
        ld_condition = MathTex(r"\text{A \textbf{nontrivial} solution exists:}", font_size=22, color=TEXT_COLOR)
        ld_condition[0][2:12].set_color(COLOR_V2)  # Highlight "nontrivial"
        ld_math = MathTex(r"\text{\textbf{At least one} } c_i \neq 0", font_size=26, color=COLOR_V3)
        ld_desc = Text("At least one vector is\na redundant combination\nof the remaining vectors.", font_size=16, color=SUBTEXT_COLOR, line_spacing=1.2)
        ld_status = Text("Contains Redundancy ✗", font_size=18, weight=BOLD, color=COLOR_V3)

        ld_content = VGroup(ld_title, ld_condition, ld_math, ld_desc, ld_status).arrange(DOWN, buff=0.24).move_to(right_box)
        right_panel = VGroup(right_box, ld_content)

        # Animate Left Side (Linearly Independent)
        self.play(
            Create(divider),
            FadeIn(left_panel, shift=RIGHT * 0.2),
            run_time=1.4
        )

        # Animate Right Side (Linearly Dependent)
        self.play(
            FadeIn(right_panel, shift=LEFT * 0.2),
            run_time=1.4
        )

        # Highlight the key mathematical phrases: "ONLY" vs "At least one ci != 0"
        self.play(
            Indicate(li_math, color=COLOR_HIGHLIGHT, scale_factor=1.15),
            Indicate(ld_math, color=COLOR_V3, scale_factor=1.15),
            run_time=1.4
        )

        # Hold on final clean frame until audio completes at 52.08s
        self.wait(7.6)  # Exactly completes the 52.08s audio duration
