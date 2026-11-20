"""
Scene 3: Geometric Intuition and Span
College-level Linear Algebra Visual Animation
Synchronized with external voiceover: audio/scene_03.mp3 (123.76s).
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


class Scene03Geometry(Scene):
    """
    Synchronized Timeline with audio/scene_03.mp3 (123.76 seconds total):
    - 00:00.0 - 00:17.4 (17.4s): Introduction to Geometric Intuition in R^2.
    - 00:17.4 - 00:44.6 (27.2s): Independent vectors v1=(2,0), v2=(0,2), combinations (2a, 2b), (1,1).
    - 00:44.6 - 01:06.7 (22.1s): Understanding Span: Span{v1, v2} = R^2, two independent directions.
    - 01:06.7 - 01:33.3 (26.6s): Dependent vectors v1=(2,2), v2=(4,4), trapped on line y = x.
    - 01:33.3 - 01:56.5 (23.2s): Side-by-side comparison: Entire R^2 vs. 1D Line (Redundancy).
    - 01:56.5 - 02:03.76 (7.26s): Transition to worked algebraic example.
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # -------------------------------------------------------------
        # Audio Integration Setup
        # Checks for audio file at standard locations: audio/scene_03.mp3
        # -------------------------------------------------------------
        audio_paths = [
            Path("audio/scene_03.mp3"),
            Path("../audio/scene_03.mp3"),
            Path("code/audio/scene_03.mp3"),
            Path("media/audio/Scene_03.mp3"),
            Path("../media/audio/Scene_03.mp3"),
            Path("code/media/audio/Scene_03.mp3"),
        ]
        audio_file = None
        for p in audio_paths:
            if p.is_file():
                audio_file = str(p)
                break

        if audio_file:
            self.add_sound(audio_file)

        # =========================================================================
        # PART 1: MOVING FROM ALGEBRA TO GEOMETRY (00:00 - 00:17.4 | 17.4s)
        # Narration: "Now that we understand the algebra, let's explore what linear
        #             independence looks like geometrically. In two dimensions, we can
        #             visualize vectors as arrows starting from the origin. Let's compare
        #             two different pairs of vectors to see how independence and
        #             dependence shape the space they can reach."
        # =========================================================================
        header = Text("GEOMETRIC INTUITION", font_size=28, weight=BOLD, color=TEXT_COLOR)
        header.to_edge(UP, buff=0.45)
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=1.2)

        # Main interactive coordinate plane
        plane = get_base_plane(x_range=[-4.2, 4.5, 1], y_range=[-3.0, 3.2, 1])
        plane.scale(0.88)
        plane.shift(LEFT * 1.5 + DOWN * 0.25)

        origin_dot = Dot(plane.c2p(0, 0), radius=0.06, color=SUBTEXT_COLOR)
        origin_label = MathTex("(0,0)", font_size=FONT_LABEL - 4, color=SUBTEXT_COLOR)
        origin_label.next_to(origin_dot, DL, buff=0.12)

        x_axis_lbl = MathTex("x", font_size=22, color=SUBTEXT_COLOR).next_to(plane.c2p(4.3, 0), RIGHT, buff=0.1)
        y_axis_lbl = MathTex("y", font_size=22, color=SUBTEXT_COLOR).next_to(plane.c2p(0, 3.0), UP, buff=0.1)

        self.play(
            Create(plane),
            FadeIn(origin_dot),
            FadeIn(origin_label),
            FadeIn(x_axis_lbl),
            FadeIn(y_axis_lbl),
            run_time=1.8
        )

        # Right side: Overview badge
        right_panel_x = 4.0
        intro_badge = RoundedRectangle(
            corner_radius=0.15,
            width=3.8,
            height=3.4,
            fill_color="#121824",
            fill_opacity=0.85,
            stroke_color=AXIS_COLOR,
            stroke_width=1.5
        ).move_to(RIGHT * right_panel_x + DOWN * 0.25)

        intro_badge_title = Text("Two Case Studies", font_size=20, weight=BOLD, color=COLOR_HIGHLIGHT)
        intro_case1 = Text("Case 1: Independent\nPerpendicular directions", font_size=15, color=COLOR_V1, line_spacing=1.2)
        intro_case2 = Text("Case 2: Dependent\nParallel collinear vectors", font_size=15, color=COLOR_V3, line_spacing=1.2)
        intro_goal = Text("Question:\nWhat space can each pair reach?", font_size=15, color=TEXT_COLOR, line_spacing=1.2)

        intro_content = VGroup(intro_badge_title, intro_case1, intro_case2, intro_goal).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(intro_badge)
        intro_card = VGroup(intro_badge, intro_content)

        self.play(FadeIn(intro_card, shift=UP * 0.2), run_time=1.4)
        self.wait(13.0)  # Reaches exactly 00:17.4 (end of Part 1 pause)

        # =========================================================================
        # PART 2: INDEPENDENT VECTORS & LINEAR COMBINATIONS (00:17.4 - 00:44.6 | 27.2s)
        # Narration: "First, consider two perpendicular vectors: v one at two comma zero,
        #             pointing along the x-axis, and v two at zero comma two, pointing along
        #             the y-axis. When we form a linear combination a times v one plus b times
        #             v two, we are scaling v one by a and v two by b, giving us the vector
        #             two a comma two b. By choosing different values for a and b—positive,
        #             negative, or zero—we can move horizontally by any amount and vertically
        #             by any amount. For example, setting both coefficients to one half gives
        #             the point one comma one."
        # =========================================================================
        # Fade out intro card on right
        self.play(FadeOut(intro_card), run_time=0.8)

        # Independent Vectors: v1 = (2, 0) and v2 = (0, 2)
        v1 = create_vector_arrow(plane, [2, 0], COLOR_V1)
        v1_lbl = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}", font_size=26, color=COLOR_V1)
        v1_lbl.next_to(plane.c2p(2, 0), DOWN + RIGHT, buff=0.15)

        v2 = create_vector_arrow(plane, [0, 2], COLOR_V2)
        v2_lbl = MathTex(r"\mathbf{v}_2 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}", font_size=26, color=COLOR_V2)
        v2_lbl.next_to(plane.c2p(0, 2), UP + LEFT, buff=0.15)

        # Perpendicular symbol at origin
        sq_corner = Square(side_length=0.35, stroke_color=SUBTEXT_COLOR, stroke_width=1.5)
        sq_corner.move_to(plane.c2p(0.175, 0.175))

        self.play(
            GrowArrow(v1),
            FadeIn(v1_lbl, shift=RIGHT * 0.2),
            run_time=1.2
        )
        self.play(
            GrowArrow(v2),
            FadeIn(v2_lbl, shift=UP * 0.2),
            Create(sq_corner),
            run_time=1.2
        )

        # Right Panel: Linear Combination Algebra
        math_card_bg = RoundedRectangle(
            corner_radius=0.15,
            width=4.3,
            height=4.6,
            fill_color="#121824",
            fill_opacity=0.85,
            stroke_color=AXIS_COLOR,
            stroke_width=1.5
        ).move_to(RIGHT * right_panel_x + DOWN * 0.25)

        combo_title = Text("Linear Combination", font_size=19, weight=BOLD, color=COLOR_HIGHLIGHT)
        combo_eq1 = MathTex(r"a\mathbf{v}_1 + b\mathbf{v}_2", font_size=26, color=TEXT_COLOR)
        combo_eq2 = MathTex(r"= a\begin{bmatrix} 2 \\ 0 \end{bmatrix} + b\begin{bmatrix} 0 \\ 2 \end{bmatrix}", font_size=24, color=TEXT_COLOR)
        combo_eq3 = MathTex(r"= \begin{bmatrix} 2a \\ 2b \end{bmatrix}", font_size=26, color=COLOR_HIGHLIGHT)

        # Color the scalars in amber
        combo_eq1[0][0].set_color(COLOR_V2)
        combo_eq1[0][3].set_color(COLOR_V2)
        combo_eq2[0][1].set_color(COLOR_V2)
        combo_eq2[0][8].set_color(COLOR_V2)
        combo_eq3[0][1:3].set_color(COLOR_V2)
        combo_eq3[0][3:5].set_color(COLOR_V2)

        freedom_note = Text("Independent control of\nhorizontal & vertical motion", font_size=15, color=SUBTEXT_COLOR, line_spacing=1.2)

        # Worked example: a = 1/2, b = 1/2 => (1, 1)
        example_lbl = Text("Example: a = 1/2, b = 1/2", font_size=16, weight=BOLD, color=COLOR_V2)
        example_eq = MathTex(r"\frac{1}{2}\mathbf{v}_1 + \frac{1}{2}\mathbf{v}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}", font_size=24, color=COLOR_HIGHLIGHT)

        algebra_group = VGroup(
            combo_title,
            combo_eq1,
            combo_eq2,
            combo_eq3,
            freedom_note,
            example_lbl,
            example_eq
        ).arrange(DOWN, buff=0.22).move_to(math_card_bg)

        self.play(
            FadeIn(math_card_bg),
            FadeIn(combo_title),
            Write(combo_eq1),
            Write(combo_eq2),
            Write(combo_eq3),
            run_time=2.4
        )
        self.play(FadeIn(freedom_note), run_time=1.0)

        # Demonstrate (1,1) point in coordinate plane
        dot_11 = Dot(plane.c2p(1, 1), radius=0.08, color=COLOR_HIGHLIGHT)
        lbl_11 = MathTex("(1, 1)", font_size=22, color=COLOR_HIGHLIGHT).next_to(dot_11, UR, buff=0.1)
        proj_h1 = DashedLine(plane.c2p(0, 1), plane.c2p(1, 1), color=COLOR_MUTED, stroke_width=1.5)
        proj_v1 = DashedLine(plane.c2p(1, 0), plane.c2p(1, 1), color=COLOR_MUTED, stroke_width=1.5)

        self.play(
            FadeIn(example_lbl),
            Write(example_eq),
            FadeIn(dot_11),
            FadeIn(lbl_11),
            Create(proj_h1),
            Create(proj_v1),
            run_time=1.8
        )
        self.wait(18.8)  # Reaches exactly 00:44.6 (end of Part 2)

        # =========================================================================
        # PART 3: UNDERSTANDING THE SPAN (00:44.6 - 01:06.7 | 22.1s)
        # Narration: "The collection of all points we can reach this way is called the
        #             span of the vectors. Because v one and v two point in genuinely
        #             independent directions, their combinations can reach every single
        #             point in the entire two-dimensional plane. We write this as:
        #             the span of v one and v two equals R two. Two independent vectors
        #             are enough to generate the entire plane."
        # =========================================================================
        # Fade out specific example point and dashed lines to show general span
        self.play(
            FadeOut(dot_11),
            FadeOut(lbl_11),
            FadeOut(proj_h1),
            FadeOut(proj_v1),
            run_time=0.8
        )

        # 2D continuous coverage fill overlay (shaded plane region)
        # Covering coordinate window [-3.8, 4.0] x [-2.6, 2.8]
        span_overlay = Rectangle(
            width=plane.width * 0.9,
            height=plane.height * 0.9,
            fill_color=COLOR_V1,
            fill_opacity=0.18,
            stroke_color=COLOR_V1,
            stroke_width=1.5,
            stroke_opacity=0.6
        ).move_to(plane.c2p(0.1, 0.1))

        # Transform right panel into the Span definition card
        span_card_bg = math_card_bg.copy()
        span_title = Text("CONCEPT OF SPAN", font_size=20, weight=BOLD, color=COLOR_HIGHLIGHT)
        span_def = Text("Span = All reachable linear combinations", font_size=15, color=SUBTEXT_COLOR)
        span_formula = MathTex(r"\text{Span}\{\mathbf{v}_1, \mathbf{v}_2\} = \mathbb{R}^2", font_size=30, color=COLOR_HIGHLIGHT)
        span_desc1 = Text("• Reaches every point in the 2D plane", font_size=15, color=TEXT_COLOR)
        span_desc2 = Text("• Continuous 2D surface coverage", font_size=15, color=TEXT_COLOR)
        span_badge = Text("2 Independent Directions", font_size=16, weight=BOLD, color=COLOR_V1)

        span_content = VGroup(
            span_title,
            span_def,
            span_formula,
            span_desc1,
            span_desc2,
            span_badge
        ).arrange(DOWN, buff=0.25).move_to(span_card_bg)

        self.play(
            FadeIn(span_overlay),
            Transform(math_card_bg, span_card_bg),
            FadeOut(algebra_group),
            FadeIn(span_content),
            run_time=2.2
        )
        self.wait(19.1)  # Reaches exactly 01:06.7 (end of Part 3)

        # =========================================================================
        # PART 4: DEPENDENT VECTORS ALONG A LINE (01:06.7 - 01:33.3 | 26.6s)
        # Narration: "Now, let's look at a different pair: v one at two comma two, and
        #             v two at four comma four. Notice that v two is simply two times
        #             v one. They lie along the exact same line, y equals x. When we
        #             form linear combinations now, a times v one plus b times v two gives
        #             us two a plus four b comma two a plus four b. Both coordinates are
        #             always identical. No matter what scalars we choose, we are trapped
        #             along the line y equals x. We cannot move off this line into the
        #             rest of the plane."
        # =========================================================================
        # Fade out independent pair and overlay
        self.play(
            FadeOut(v1),
            FadeOut(v1_lbl),
            FadeOut(v2),
            FadeOut(v2_lbl),
            FadeOut(sq_corner),
            FadeOut(span_overlay),
            FadeOut(span_content),
            FadeOut(math_card_bg),
            run_time=1.0
        )

        # Dependent pair: v1 = (2, 2) in cyan, v2 = (4, 4) in coral (twice as long)
        v1_diag = create_vector_arrow(plane, [2, 2], COLOR_V1)
        v1_diag_lbl = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 2 \\ 2 \end{bmatrix}", font_size=24, color=COLOR_V1)
        v1_diag_lbl.next_to(plane.c2p(2, 2), UP + LEFT, buff=0.15)

        v2_diag = create_vector_arrow(plane, [4, 4], COLOR_V3, stroke_width=4.5)
        v2_diag_lbl = MathTex(r"\mathbf{v}_2 = \begin{bmatrix} 4 \\ 4 \end{bmatrix}", font_size=24, color=COLOR_V3)
        v2_diag_lbl.next_to(plane.c2p(4, 4), UR, buff=0.15)

        # The infinite line y = x
        line_yx = Line(plane.c2p(-3.0, -3.0), plane.c2p(4.5, 4.5), color=COLOR_V3, stroke_width=2.5, stroke_opacity=0.85)
        line_lbl = MathTex("y = x", font_size=22, color=COLOR_V3).next_to(plane.c2p(3.5, 3.5), DOWN + RIGHT, buff=0.12)

        # Right Panel: Dependent Algebra
        dep_card_bg = RoundedRectangle(
            corner_radius=0.15,
            width=4.3,
            height=4.8,
            fill_color="#1F1318",
            fill_opacity=0.9,
            stroke_color=COLOR_V3,
            stroke_width=1.5
        ).move_to(RIGHT * right_panel_x + DOWN * 0.25)

        dep_title = Text("Collinear Vectors", font_size=20, weight=BOLD, color=COLOR_V3)
        dep_rel = MathTex(r"\mathbf{v}_2 = 2\mathbf{v}_1", font_size=28, color=COLOR_V3)
        dep_combo1 = MathTex(r"a\mathbf{v}_1 + b\mathbf{v}_2", font_size=24, color=TEXT_COLOR)
        dep_combo2 = MathTex(r"= a\begin{bmatrix} 2 \\ 2 \end{bmatrix} + b\begin{bmatrix} 4 \\ 4 \end{bmatrix}", font_size=22, color=TEXT_COLOR)
        dep_combo3 = MathTex(r"= \begin{bmatrix} 2a+4b \\ 2a+4b \end{bmatrix}", font_size=24, color=COLOR_V3)
        dep_identity = MathTex(r"= \begin{bmatrix} t \\ t \end{bmatrix} \quad (t \in \mathbb{R})", font_size=24, color=COLOR_HIGHLIGHT)
        dep_trap = Text("Trapped on line y = x!\nCannot reach the rest of R²", font_size=15, color=COLOR_V3, line_spacing=1.2)

        dep_content = VGroup(
            dep_title,
            dep_rel,
            dep_combo1,
            dep_combo2,
            dep_combo3,
            dep_identity,
            dep_trap
        ).arrange(DOWN, buff=0.2).move_to(dep_card_bg)

        self.play(
            GrowArrow(v1_diag),
            FadeIn(v1_diag_lbl),
            Create(line_yx),
            FadeIn(line_lbl),
            run_time=1.4
        )
        self.play(
            GrowArrow(v2_diag),
            FadeIn(v2_diag_lbl),
            FadeIn(dep_card_bg),
            FadeIn(dep_content),
            run_time=1.6
        )

        # Demonstrate that an off-line point (0, 2) is unreachable
        unreach_dot = Dot(plane.c2p(0, 2), radius=0.08, color=COLOR_V3)
        unreach_cross = Cross(unreach_dot, stroke_color=COLOR_V3, stroke_width=3, scale_factor=0.25)
        unreach_lbl = Text("Unreachable! (x ≠ y)", font_size=15, color=COLOR_V3).next_to(unreach_dot, LEFT, buff=0.15)

        self.play(
            FadeIn(unreach_dot),
            Create(unreach_cross),
            FadeIn(unreach_lbl),
            run_time=1.4
        )
        self.wait(20.4)  # Reaches exactly 01:33.3 (end of Part 4)

        # =========================================================================
        # PART 5: COMPARING THE TWO CONFIGURATIONS (01:33.3 - 01:56.5 | 23.2s)
        # Narration: "Compare these two situations. On the left, our two vectors point
        #             in different directions and span the entire two-dimensional plane.
        #             On the right, because our second vector was just a multiple of the
        #             first, it gave us no new direction. It is redundant. The two vectors
        #             span only a one-dimensional line."
        # =========================================================================
        # Clear main plane to make way for a dual split-screen visual comparison
        self.play(
            FadeOut(plane),
            FadeOut(origin_dot),
            FadeOut(origin_label),
            FadeOut(x_axis_lbl),
            FadeOut(y_axis_lbl),
            FadeOut(v1_diag),
            FadeOut(v1_diag_lbl),
            FadeOut(v2_diag),
            FadeOut(v2_diag_lbl),
            FadeOut(line_yx),
            FadeOut(line_lbl),
            FadeOut(unreach_dot),
            FadeOut(unreach_cross),
            FadeOut(unreach_lbl),
            FadeOut(dep_card_bg),
            FadeOut(dep_content),
            run_time=1.2
        )

        # Update top header to comparison
        comp_header = Text("COMPARISON: INDEPENDENCE vs. DEPENDENCE", font_size=24, weight=BOLD, color=TEXT_COLOR)
        comp_header.to_edge(UP, buff=0.45)
        self.play(Transform(header, comp_header), run_time=0.6)

        # Central vertical divider
        divider = DashedLine(UP * 2.2, DOWN * 3.0, color=AXIS_COLOR, stroke_width=2, dash_length=0.1)

        # ----------------- LEFT CARD: INDEPENDENT -----------------
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.8,
            height=4.8,
            fill_color="#0D1E26",
            fill_opacity=0.85,
            stroke_color=COLOR_V1,
            stroke_width=2.0
        ).move_to(LEFT * 3.3 + DOWN * 0.4)

        cmp_li_title = Text("INDEPENDENT", font_size=20, weight=BOLD, color=COLOR_V1)
        cmp_li_vecs = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, \quad \mathbf{v}_2 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}", font_size=22, color=TEXT_COLOR)
        cmp_li_span = MathTex(r"\text{Span}\{\mathbf{v}_1, \mathbf{v}_2\} = \text{Entire } \mathbb{R}^2", font_size=24, color=COLOR_HIGHLIGHT)
        cmp_li_miniplane = Rectangle(width=3.6, height=1.4, fill_color=COLOR_V1, fill_opacity=0.25, stroke_color=COLOR_V1, stroke_width=1.5)
        cmp_li_mini_lbl = Text("2D Surface Coverage", font_size=14, color=COLOR_V1).move_to(cmp_li_miniplane)
        cmp_li_pts = Text("• Two genuinely independent directions\n• Neither vector is a scalar multiple\n• Every point in the plane is reachable", font_size=14, color=SUBTEXT_COLOR, line_spacing=1.3)

        cmp_left_group = VGroup(
            cmp_li_title,
            cmp_li_vecs,
            cmp_li_span,
            VGroup(cmp_li_miniplane, cmp_li_mini_lbl),
            cmp_li_pts
        ).arrange(DOWN, buff=0.2).move_to(left_box)

        # ----------------- RIGHT CARD: DEPENDENT -----------------
        right_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.8,
            height=4.8,
            fill_color="#241318",
            fill_opacity=0.85,
            stroke_color=COLOR_V3,
            stroke_width=2.0
        ).move_to(RIGHT * 3.3 + DOWN * 0.4)

        cmp_ld_title = Text("DEPENDENT", font_size=20, weight=BOLD, color=COLOR_V3)
        cmp_ld_vecs = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 2 \\ 2 \end{bmatrix}, \quad \mathbf{v}_2 = \begin{bmatrix} 4 \\ 4 \end{bmatrix} = 2\mathbf{v}_1", font_size=22, color=TEXT_COLOR)
        cmp_ld_span = MathTex(r"\text{Span}\{\mathbf{v}_1, \mathbf{v}_2\} = \text{Line } y = x", font_size=24, color=COLOR_V3)
        cmp_ld_miniline = Line(LEFT * 1.8, RIGHT * 1.8, stroke_color=COLOR_V3, stroke_width=4)
        cmp_ld_mini_lbl = Text("1D Line Collapse", font_size=14, color=COLOR_V3).next_to(cmp_ld_miniline, UP, buff=0.1)
        cmp_ld_pts = Text("• Second vector gives NO new direction\n• v2 is completely REDUNDANT\n• Cannot move off the line into R²", font_size=14, color=SUBTEXT_COLOR, line_spacing=1.3)

        cmp_right_group = VGroup(
            cmp_ld_title,
            cmp_ld_vecs,
            cmp_ld_span,
            VGroup(cmp_ld_miniline, cmp_ld_mini_lbl),
            cmp_ld_pts
        ).arrange(DOWN, buff=0.2).move_to(right_box)

        self.play(
            Create(divider),
            FadeIn(left_box),
            FadeIn(cmp_left_group),
            run_time=1.8
        )
        self.play(
            FadeIn(right_box),
            FadeIn(cmp_right_group),
            run_time=1.8
        )

        # Pulse highlight on Redundancy vs 2D Area
        self.play(
            Indicate(cmp_li_span, color=COLOR_HIGHLIGHT, scale_factor=1.1),
            Indicate(cmp_ld_span, color=COLOR_V3, scale_factor=1.1),
            run_time=1.6
        )
        self.wait(16.2)  # Reaches exactly 01:56.5 (end of Part 5)

        # =========================================================================
        # PART 6: TRANSITION TO WORKED EXAMPLE (01:56.5 - 02:03.76 | 7.26s)
        # Narration: "This is the geometric essence of linear independence: independent
        #             vectors introduce genuinely new directions of movement, while
        #             dependent vectors introduce redundancy. Next, let's translate this
        #             geometric insight back into algebra with a complete numerical test."
        # =========================================================================
        self.play(
            FadeOut(divider),
            FadeOut(left_box),
            FadeOut(cmp_left_group),
            FadeOut(right_box),
            FadeOut(cmp_right_group),
            FadeOut(header),
            run_time=1.2
        )

        trans_title = Text("FROM GEOMETRY TO ALGEBRA", font_size=FONT_TITLE - 4, weight=BOLD, color=TEXT_COLOR)
        trans_sub = Text(
            "Next: Testing Linear Independence Systematically",
            font_size=FONT_SUBTITLE - 4,
            color=COLOR_HIGHLIGHT
        )
        trans_group = VGroup(trans_title, trans_sub).arrange(DOWN, buff=0.35).center()

        self.play(Write(trans_title), run_time=1.6)
        self.play(FadeIn(trans_sub, shift=UP * 0.2), run_time=1.0)

        # Hold on transition frame until audio finishes at 123.76s
        self.wait(3.46)  # Exactly completes the 123.76s voiceover
