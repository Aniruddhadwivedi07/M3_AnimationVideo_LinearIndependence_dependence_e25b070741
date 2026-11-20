"""
Scene 4: Complete Worked Example
College-level Linear Algebra Visual Animation
Synchronized with external voiceover: audio/scene_04.mp3 (111.68s).
Following the 6-part Master Visual Timeline and established visual identity.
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


class Scene04Example(Scene):
    """
    Synchronized Timeline with audio/scene_04.mp3 (111.68 seconds total):
    - 00:00.0 - 00:22.2 (22.2s): Problem Statement & Visualizing 3 Vectors in R^2.
    - 00:22.2 - 00:41.5 (19.3s): Step 1: Setting up the Homogeneous Equation c1*v1 + c2*v2 + c3*v3 = 0.
    - 00:41.5 - 00:62.5 (21.0s): Step 2: Substituting Vectors & Matrix/Component Simplification.
    - 00:62.5 - 00:76.8 (14.3s): Step 3: System of Equations & Free Variable Analysis.
    - 00:76.8 - 00:87.5 (10.7s): Step 4: Solving for Nontrivial Solution with c3 = 1.
    - 00:87.5 - 01:11.68 (24.18s): Step 5: Verification (-v1 - v2 + v3 = 0) & Linear Dependence Verdict.
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # Audio Integration Setup
        audio_paths = [
            Path("audio/scene_04.mp3"),
            Path("../audio/scene_04.mp3"),
            Path("code/audio/scene_04.mp3"),
            Path("media/audio/Scene_04.mp3"),
            Path("../media/audio/Scene_04.mp3"),
            Path("code/media/audio/Scene_04.mp3"),
        ]
        audio_file = None
        for p in audio_paths:
            if p.is_file():
                audio_file = str(p)
                break

        if audio_file:
            self.add_sound(audio_file)

        # =========================================================================
        # PART 1: PROBLEM STATEMENT & 2D VECTORS (00:00.0 - 00:22.2 | 22.2s)
        # Narration:
        # "Now, let's work through a complete example step by step to test for linear
        #  independence algebraically. Consider three vectors in R two: v one equals
        #  one comma zero, v two equals zero comma one, and v three equals one comma one.
        #  Are these vectors linearly independent, or are they linearly dependent?"
        # =========================================================================
        header = Text("WORKED ALGEBRAIC EXAMPLE", font_size=28, weight=BOLD, color=TEXT_COLOR)
        header.to_edge(UP, buff=0.45)
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=1.0)
        self.wait(1.5)

        # Left: 2D Coordinate Plane
        plane = NumberPlane(
            x_range=[-0.5, 2.5, 1],
            y_range=[-0.5, 2.5, 1],
            x_length=4.4,
            y_length=4.4,
            background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 1.2, "stroke_opacity": 0.6},
            axis_config={"stroke_color": AXIS_COLOR, "stroke_width": 2, "include_numbers": True, "font_size": 18},
        )
        plane.to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)

        plane_title = Text("Vectors in ℝ²", font_size=20, color=SUBTEXT_COLOR).next_to(plane, UP, buff=0.25)

        # Three vectors: v1=[1,0], v2=[0,1], v3=[1,1]
        v1_arrow = create_vector_arrow(plane, [1, 0], color=COLOR_V1, stroke_width=4.5)
        v2_arrow = create_vector_arrow(plane, [0, 1], color=COLOR_V2, stroke_width=4.5)
        v3_arrow = create_vector_arrow(plane, [1, 1], color=COLOR_HIGHLIGHT, stroke_width=4.5)

        v1_lbl = MathTex(r"\mathbf{v}_1 = \begin{bmatrix}1\\0\end{bmatrix}", font_size=22, color=COLOR_V1)
        v1_lbl.next_to(plane.c2p(1, 0), DOWN + RIGHT, buff=0.15)

        v2_lbl = MathTex(r"\mathbf{v}_2 = \begin{bmatrix}0\\1\end{bmatrix}", font_size=22, color=COLOR_V2)
        v2_lbl.next_to(plane.c2p(0, 1), UP + LEFT, buff=0.15)

        v3_lbl = MathTex(r"\mathbf{v}_3 = \begin{bmatrix}1\\1\end{bmatrix}", font_size=22, color=COLOR_HIGHLIGHT)
        v3_lbl.next_to(plane.c2p(1, 1), UP + RIGHT, buff=0.15)

        # Right: Question card
        q_card = RoundedRectangle(
            corner_radius=0.15, width=5.6, height=3.6,
            fill_color="#121824", fill_opacity=0.9, stroke_color=AXIS_COLOR, stroke_width=1.5
        ).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.3)

        q_badge = Text("CORE QUESTION", font_size=18, weight=BOLD, color=COLOR_V2).next_to(q_card.get_top(), DOWN, buff=0.35)
        q_text1 = Text("Given the set of vectors:", font_size=20, color=TEXT_COLOR).next_to(q_badge, DOWN, buff=0.3)
        q_math = MathTex(r"S = \{ \mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3 \}", font_size=26, color=TEXT_COLOR).next_to(q_text1, DOWN, buff=0.25)
        q_line = Line(LEFT * 2.2, RIGHT * 2.2, stroke_color="#232D42", stroke_width=1.5).next_to(q_math, DOWN, buff=0.25)
        q_text2 = Text("Linearly Independent or Dependent?", font_size=20, weight=BOLD, color=COLOR_HIGHLIGHT).next_to(q_line, DOWN, buff=0.25)

        q_group = VGroup(q_card, q_badge, q_text1, q_math, q_line, q_text2)

        # Animation sequence matching audio timestamps
        self.play(Create(plane), FadeIn(plane_title), run_time=2.0)
        # 00:08.5 - v1
        self.play(GrowArrow(v1_arrow), FadeIn(v1_lbl), run_time=1.5)
        # 00:09.7 - v2 and v3
        self.play(
            GrowArrow(v2_arrow), FadeIn(v2_lbl),
            GrowArrow(v3_arrow), FadeIn(v3_lbl),
            run_time=2.2
        )
        # 00:12.5 - Question card
        self.play(FadeIn(q_group, shift=LEFT * 0.3), run_time=2.0)
        # Pulse question badge
        self.play(Indicate(q_text2, color=COLOR_HIGHLIGHT, scale_factor=1.05), run_time=1.5)
        # Hold until 22.2s (spent: 1.0 + 1.5 + 2.0 + 1.5 + 2.2 + 2.0 + 1.5 = 11.7s -> wait 10.5s)
        self.wait(10.5)

        # Cleanup Part 1 elements
        part1_group = VGroup(plane, plane_title, v1_arrow, v2_arrow, v3_arrow, v1_lbl, v2_lbl, v3_lbl, q_group)
        self.play(FadeOut(part1_group), run_time=1.2)

        # =========================================================================
        # PART 2: STEP 1 - THE HOMOGENEOUS EQUATION (00:22.2 - 00:41.5 | 19.3s)
        # Narration:
        # "To find out, we set up the vector equation: c one times v one, plus c two
        #  times v two, plus c three times v three, equals the zero vector.
        #  Here, c one, c two, and c three are unknown scalars that we need to determine."
        # =========================================================================
        step1_badge = RoundedRectangle(
            corner_radius=0.12, width=4.8, height=0.6,
            fill_color="#182234", fill_opacity=0.85, stroke_color=COLOR_V1, stroke_width=1.5
        ).to_edge(UP, buff=1.2)
        step1_title = Text("STEP 1: THE HOMOGENEOUS EQUATION", font_size=18, weight=BOLD, color=COLOR_V1).move_to(step1_badge)
        step1_header = VGroup(step1_badge, step1_title)

        self.play(FadeIn(step1_header, shift=DOWN * 0.2), run_time=1.0)

        # Homogeneous Equation: c1 v1 + c2 v2 + c3 v3 = 0
        eq_box = RoundedRectangle(
            corner_radius=0.2, width=9.2, height=2.0,
            fill_color="#101622", fill_opacity=0.9, stroke_color="#2D3B52", stroke_width=1.5
        ).shift(UP * 0.6)

        eq_tex = MathTex(
            r"c_1", r"\mathbf{v}_1", r"+", r"c_2", r"\mathbf{v}_2", r"+", r"c_3", r"\mathbf{v}_3", r"=", r"\mathbf{0}",
            font_size=40
        ).move_to(eq_box)
        eq_tex.set_color_by_tex(r"c_1", COLOR_V2)
        eq_tex.set_color_by_tex(r"\mathbf{v}_1", COLOR_V1)
        eq_tex.set_color_by_tex(r"c_2", COLOR_V2)
        eq_tex.set_color_by_tex(r"\mathbf{v}_2", COLOR_V2)
        eq_tex.set_color_by_tex(r"c_3", COLOR_V2)
        eq_tex.set_color_by_tex(r"\mathbf{v}_3", COLOR_HIGHLIGHT)
        eq_tex.set_color_by_tex(r"\mathbf{0}", TEXT_COLOR)

        eq_full = VGroup(eq_box, eq_tex)

        # Scalars Legend Card below
        legend_card = RoundedRectangle(
            corner_radius=0.15, width=9.2, height=1.6,
            fill_color="#121927", fill_opacity=0.85, stroke_color="#202A3C", stroke_width=1.2
        ).next_to(eq_box, DOWN, buff=0.6)

        legend_title = Text("Unknown Scalars to Determine:", font_size=20, weight=BOLD, color=SUBTEXT_COLOR).shift(DOWN * 1.0)
        legend_content = MathTex(
            r"c_1, c_2, c_3 \in \mathbb{R}",
            font_size=28, color=COLOR_V2
        ).next_to(legend_title, DOWN, buff=0.2)
        legend_group = VGroup(legend_card, legend_title, legend_content)

        # Animate Homogeneous equation
        self.play(Create(eq_box), Write(eq_tex), run_time=2.5)
        self.wait(1.5)

        # Pulse the scalar coefficients
        self.play(FadeIn(legend_group, shift=UP * 0.2), run_time=1.5)
        self.play(
            Indicate(eq_tex[0], color=COLOR_V2, scale_factor=1.2),
            Indicate(eq_tex[3], color=COLOR_V2, scale_factor=1.2),
            Indicate(eq_tex[6], color=COLOR_V2, scale_factor=1.2),
            run_time=2.0
        )
        # Total time Part 2: 1.2(fadeout) + 1.0 + 2.5 + 1.5 + 1.5 + 2.0 = 9.7s -> wait 9.6s to hit 41.5s
        self.wait(9.6)

        # Cleanup Part 2 header and legend
        self.play(FadeOut(step1_header), FadeOut(legend_group), run_time=1.0)

        # =========================================================================
        # PART 3: STEP 2 - SUBSTITUTION & SIMPLIFICATION (00:41.5 - 00:62.5 | 21.0s)
        # Narration:
        # "Substituting our vectors into this equation gives: c one times one zero, plus
        #  c two times zero one, plus c three times one one, equals zero zero.
        #  Multiplying the scalars into each vector and combining the components,
        #  we get the single vector equation: c one plus c three on top, and c two plus
        #  c three on the bottom, equals zero zero."
        # =========================================================================
        step2_badge = RoundedRectangle(
            corner_radius=0.12, width=5.6, height=0.6,
            fill_color="#182234", fill_opacity=0.85, stroke_color=COLOR_V1, stroke_width=1.5
        ).to_edge(UP, buff=1.2)
        step2_title = Text("STEP 2: VECTOR SUBSTITUTION", font_size=18, weight=BOLD, color=COLOR_V1).move_to(step2_badge)
        step2_header = VGroup(step2_badge, step2_title)

        self.play(FadeIn(step2_header, shift=DOWN * 0.2), run_time=0.8)

        # Move eq_box higher to make room
        self.play(eq_box.animate.shift(UP * 0.8), eq_tex.animate.shift(UP * 0.8), run_time=1.0)

        # Substituted Equation:
        # c1 [1, 0]^T + c2 [0, 1]^T + c3 [1, 1]^T = [0, 0]^T
        sub_box = RoundedRectangle(
            corner_radius=0.15, width=9.6, height=1.6,
            fill_color="#101622", fill_opacity=0.9, stroke_color="#2D3B52", stroke_width=1.5
        ).shift(UP * 0.2)

        sub_tex = MathTex(
            r"c_1 \begin{bmatrix} 1 \\ 0 \end{bmatrix}",
            r"+",
            r"c_2 \begin{bmatrix} 0 \\ 1 \end{bmatrix}",
            r"+",
            r"c_3 \begin{bmatrix} 1 \\ 1 \end{bmatrix}",
            r"=",
            r"\begin{bmatrix} 0 \\ 0 \end{bmatrix}",
            font_size=32
        ).move_to(sub_box)
        sub_tex.set_color_by_tex(r"c_1", COLOR_V2)
        sub_tex.set_color_by_tex(r"c_2", COLOR_V2)
        sub_tex.set_color_by_tex(r"c_3", COLOR_V2)

        # Scaled and Combined:
        # [c1 + c3, c2 + c3]^T = [0, 0]^T
        comb_box = RoundedRectangle(
            corner_radius=0.15, width=6.2, height=1.7,
            fill_color="#121A2A", fill_opacity=0.95, stroke_color=COLOR_HIGHLIGHT, stroke_width=1.8
        ).shift(DOWN * 1.8)

        comb_tex = MathTex(
            r"\begin{bmatrix} c_1 + c_3 \\ c_2 + c_3 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}",
            font_size=36, color=TEXT_COLOR
        ).move_to(comb_box)

        # Arrow indicating simplification
        simp_arrow = Arrow(
            sub_box.get_bottom(), comb_box.get_top(),
            buff=0.15, color=SUBTEXT_COLOR, stroke_width=2.5, max_tip_length_to_length_ratio=0.25
        )
        simp_label = Text("Combine components", font_size=16, color=SUBTEXT_COLOR).next_to(simp_arrow, RIGHT, buff=0.2)

        # Animate substituted equation
        self.play(Create(sub_box), Write(sub_tex), run_time=2.5)
        self.wait(2.5)

        # 00:52.8: Multiplying scalars and combining
        self.play(GrowArrow(simp_arrow), FadeIn(simp_label), run_time=1.2)
        self.play(Create(comb_box), Write(comb_tex), run_time=2.2)

        # Highlight components: top vs bottom
        self.play(Indicate(comb_tex, color=COLOR_HIGHLIGHT, scale_factor=1.05), run_time=1.5)
        # Part 3 timing: 1.0(prev fade) + 0.8 + 1.0 + 2.5 + 2.5 + 1.2 + 2.2 + 1.5 = 12.7s -> wait 8.3s to reach 62.5s
        self.wait(8.3)

        # Clear upper equations for Part 4
        self.play(
            FadeOut(eq_box), FadeOut(eq_tex),
            FadeOut(sub_box), FadeOut(sub_tex),
            FadeOut(simp_arrow), FadeOut(simp_label),
            FadeOut(step2_header),
            comb_box.animate.move_to(UP * 1.8),
            comb_tex.animate.move_to(UP * 1.8),
            run_time=1.5
        )

        # =========================================================================
        # PART 4: STEP 3 - SYSTEM OF EQUATIONS & FREE VARIABLE (00:62.5 - 00:76.8 | 14.3s)
        # Narration:
        # "For two vectors to be equal, their corresponding components must match.
        #  This gives us a system of two equations: c one plus c three equals zero,
        #  and c two plus c three equals zero.
        #  Notice that we have two equations but three unknowns, which means we have
        #  a free variable."
        # =========================================================================
        step3_badge = RoundedRectangle(
            corner_radius=0.12, width=6.0, height=0.6,
            fill_color="#182234", fill_opacity=0.85, stroke_color=COLOR_V1, stroke_width=1.5
        ).to_edge(UP, buff=0.45)
        step3_title = Text("STEP 3: SYSTEM OF EQUATIONS", font_size=18, weight=BOLD, color=COLOR_V1).move_to(step3_badge)
        step3_header = VGroup(step3_badge, step3_title)

        self.play(FadeIn(step3_header, shift=DOWN * 0.2), run_time=0.8)

        # Split into two scalar equations
        sys_box = RoundedRectangle(
            corner_radius=0.15, width=6.8, height=1.8,
            fill_color="#101622", fill_opacity=0.9, stroke_color="#2D3B52", stroke_width=1.5
        ).shift(UP * 0.4)

        eq1 = MathTex(r"c_1 + c_3 = 0 \quad \text{(row 1)}", font_size=26, color=TEXT_COLOR)
        eq2 = MathTex(r"c_2 + c_3 = 0 \quad \text{(row 2)}", font_size=26, color=TEXT_COLOR)
        sys_group = VGroup(eq1, eq2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(sys_box)

        self.play(Create(sys_box), Write(sys_group), run_time=2.2)
        self.wait(1.5)

        # Analysis Card: 2 Equations, 3 Unknowns -> Free Variable
        free_var_card = RoundedRectangle(
            corner_radius=0.15, width=9.2, height=1.8,
            fill_color="#131B2A", fill_opacity=0.95, stroke_color=COLOR_V2, stroke_width=1.8
        ).shift(DOWN * 1.8)

        free_var_badge = Text("KEY ALGEBRAIC OBSERVATION", font_size=18, weight=BOLD, color=COLOR_V2).shift(DOWN * 1.25)
        free_var_text1 = Text("2 Equations  vs  3 Unknowns (c₁, c₂, c₃)", font_size=22, weight=BOLD, color=TEXT_COLOR).next_to(free_var_badge, DOWN, buff=0.2)
        free_var_text2 = Text("→ More unknowns than equations implies at least one FREE VARIABLE!", font_size=18, color=COLOR_HIGHLIGHT).next_to(free_var_text1, DOWN, buff=0.15)
        free_var_group = VGroup(free_var_card, free_var_badge, free_var_text1, free_var_text2)

        self.play(FadeIn(free_var_group, shift=UP * 0.2), run_time=1.8)
        self.play(Indicate(free_var_text2, color=COLOR_HIGHLIGHT, scale_factor=1.05), run_time=1.5)

        # Part 4 timing: 1.5(trans) + 0.8 + 2.2 + 1.5 + 1.8 + 1.5 = 9.3s -> wait 5.0s to reach 76.8s
        self.wait(5.0)

        # Clear step 3 header and combined equation, keep system equations on left
        self.play(
            FadeOut(step3_header),
            FadeOut(comb_box), FadeOut(comb_tex),
            FadeOut(free_var_group),
            sys_box.animate.scale(0.85).to_corner(UL, buff=0.6).shift(DOWN * 0.6),
            sys_group.animate.scale(0.85).to_corner(UL, buff=0.8).shift(DOWN * 0.6),
            run_time=1.2
        )

        # =========================================================================
        # PART 5: STEP 4 - SOLVING WITH c3 = 1 (00:76.8 - 00:87.5 | 10.7s)
        # Narration:
        # "Let's choose c three equals one.
        #  From the first equation, c one plus one equals zero, which means c one
        #  equals negative one.
        #  From the second equation, c two plus one equals zero, giving c two
        #  equals negative one."
        # =========================================================================
        step4_badge = RoundedRectangle(
            corner_radius=0.12, width=6.2, height=0.6,
            fill_color="#182234", fill_opacity=0.85, stroke_color=COLOR_V1, stroke_width=1.5
        ).to_edge(UP, buff=0.45)
        step4_title = Text("STEP 4: SOLVING FOR NONTRIVIAL VALUES", font_size=18, weight=BOLD, color=COLOR_V1).move_to(step4_badge)
        step4_header = VGroup(step4_badge, step4_title)

        self.play(FadeIn(step4_header, shift=DOWN * 0.2), run_time=0.8)

        # Solution derivation workspace (Right side)
        derive_box = RoundedRectangle(
            corner_radius=0.15, width=7.2, height=4.2,
            fill_color="#101622", fill_opacity=0.9, stroke_color="#2D3B52", stroke_width=1.5
        ).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.3)

        # 1. Assign c3 = 1
        assign_badge = RoundedRectangle(
            corner_radius=0.1, width=3.4, height=0.55,
            fill_color="#221C10", fill_opacity=0.9, stroke_color=COLOR_V2, stroke_width=1.5
        )
        assign_text = MathTex(r"\text{Choose free variable: } c_3 = 1", font_size=22, color=COLOR_V2).move_to(assign_badge)
        assign_group = VGroup(assign_badge, assign_text).next_to(derive_box.get_top(), DOWN, buff=0.35)

        # 2. Solve c1 + 1 = 0 => c1 = -1
        solve1 = MathTex(r"c_1 + (1) = 0 \implies c_1 = -1", font_size=26, color=TEXT_COLOR)
        box1 = SurroundingRectangle(solve1, color=COLOR_V1, buff=0.12, stroke_width=1.2)
        s1_group = VGroup(solve1, box1).next_to(assign_group, DOWN, buff=0.35)

        # 3. Solve c2 + 1 = 0 => c2 = -1
        solve2 = MathTex(r"c_2 + (1) = 0 \implies c_2 = -1", font_size=26, color=TEXT_COLOR)
        box2 = SurroundingRectangle(solve2, color=COLOR_V2, buff=0.12, stroke_width=1.2)
        s2_group = VGroup(solve2, box2).next_to(s1_group, DOWN, buff=0.3)

        self.play(Create(derive_box), FadeIn(assign_group, shift=UP * 0.1), run_time=1.5)
        # 00:80.0: From first equation
        self.play(Write(s1_group), run_time=1.8)
        # 00:83.2: From second equation
        self.play(Write(s2_group), run_time=1.8)

        # Part 5 timing: 1.2(trans) + 0.8 + 1.5 + 1.8 + 1.8 = 7.1s -> wait 3.6s to reach 87.5s
        self.wait(3.6)

        # Cleanup derivation for Part 6 final verification
        self.play(
            FadeOut(step4_header),
            FadeOut(sys_box), FadeOut(sys_group),
            FadeOut(derive_box), FadeOut(assign_group), FadeOut(s1_group), FadeOut(s2_group),
            run_time=1.2
        )

        # =========================================================================
        # PART 6: STEP 5 & VERDICT - VERIFICATION & DEPENDENCE (00:87.5 - 01:11.68 | 24.18s)
        # Narration:
        # "We have found a solution: c one equals negative one, c two equals negative one,
        #  and c three equals one. These coefficients are not all zero.
        #  In fact, negative v one minus v two plus v three equals zero.
        #  Because a nontrivial solution exists, these three vectors are linearly dependent.
        #  In the next scene, we will explore the geometric meaning behind this
        #  algebraic result."
        # =========================================================================
        # Solution Card (Upper)
        sol_box = RoundedRectangle(
            corner_radius=0.18, width=10.0, height=2.0,
            fill_color="#121B2A", fill_opacity=0.95, stroke_color=COLOR_HIGHLIGHT, stroke_width=2.0
        ).shift(UP * 1.5)

        sol_title = Text("NONTRIVIAL SOLUTION FOUND", font_size=18, weight=BOLD, color=COLOR_HIGHLIGHT).shift(UP * 2.15)
        sol_values = MathTex(
            r"(c_1, c_2, c_3) = (-1, -1, 1) \neq (0, 0, 0)",
            font_size=32, color=TEXT_COLOR
        ).shift(UP * 1.5)
        sol_badge = Text("Coefficients are NOT all zero!", font_size=18, color=COLOR_V2).shift(UP * 0.85)

        sol_group = VGroup(sol_box, sol_title, sol_values, sol_badge)

        self.play(FadeIn(sol_group, shift=DOWN * 0.2), run_time=1.8)
        self.wait(1.5)

        # Verification Formula: -v1 - v2 + v3 = 0 <=> v3 = v1 + v2
        verif_box = RoundedRectangle(
            corner_radius=0.15, width=10.0, height=1.6,
            fill_color="#101622", fill_opacity=0.9, stroke_color="#2D3B52", stroke_width=1.5
        ).shift(DOWN * 0.45)

        verif_tex1 = MathTex(
            r"(-1)\mathbf{v}_1 + (-1)\mathbf{v}_2 + (1)\mathbf{v}_3 = \mathbf{0}",
            font_size=28, color=TEXT_COLOR
        ).shift(DOWN * 0.2)
        verif_tex2 = MathTex(
            r"\implies \mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2 \quad \text{(redundant direction)}",
            font_size=26, color=COLOR_HIGHLIGHT
        ).shift(DOWN * 0.7)

        verif_group = VGroup(verif_box, verif_tex1, verif_tex2)

        self.play(Create(verif_box), Write(verif_tex1), run_time=2.0)
        self.play(Write(verif_tex2), run_time=1.8)

        # Final Verdict Banner (00:98.5)
        verdict_card = RoundedRectangle(
            corner_radius=0.15, width=10.0, height=1.3,
            fill_color="#201216", fill_opacity=0.95, stroke_color=COLOR_MUTED, stroke_width=2.0
        ).shift(DOWN * 2.1)

        verdict_text = Text("CONCLUSION: THE VECTORS ARE LINEARLY DEPENDENT", font_size=20, weight=BOLD, color=COLOR_MUTED).move_to(verdict_card)
        verdict_group = VGroup(verdict_card, verdict_text)

        self.play(FadeIn(verdict_group, shift=UP * 0.2), run_time=1.5)
        self.play(Indicate(verdict_text, color=COLOR_MUTED, scale_factor=1.05), run_time=1.5)

        # Transition to Scene 5 tease (01:00.96 - 01:11.68)
        self.wait(2.0)
        scene5_banner = Text(
            "Next Scene: Geometric Meaning & 3D Vector Spaces",
            font_size=18, color=SUBTEXT_COLOR
        ).next_to(verdict_card, DOWN, buff=0.25)
        self.play(FadeIn(scene5_banner, shift=UP * 0.1), run_time=1.2)

        # Final hold:
        # Part 6 timeline: 1.2(trans) + 1.8 + 1.5 + 2.0 + 1.8 + 1.5 + 1.5 + 2.0 + 1.2 = 14.5s
        # Total scene duration target: 111.68s
        # Total accumulated before hold: 87.5 + 14.5 = 102.0s
        # Remaining to hit exactly 111.68s: 111.68 - 102.0 = 9.68s
        self.wait(9.68)
