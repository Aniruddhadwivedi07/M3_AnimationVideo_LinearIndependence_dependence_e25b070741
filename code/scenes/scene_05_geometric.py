"""
Scene 5: Geometric Meaning & Basis
College-level Linear Algebra Visual Animation
Synchronized with external voiceover: audio/scene_05.mp3 (~73 seconds).
Follows the established visual identity from Scenes 1–4.

Master Timeline:
  - 00:00–00:12 (12s)  : Reconnect with Scene 4 result; display −v₁ − v₂ + v₃ = 0
  - 00:12–00:25 (13s)  : Rearrange to v₃ = v₁ + v₂
  - 00:25–00:40 (15s)  : Head-to-tail geometric construction on coordinate plane
  - 00:40–00:52 (12s)  : Fade v₃; show Span{v₁,v₂} = ℝ²
  - 00:52–01:13 (21s)  : Introduce BASIS: Independence + Spanning → Basis
"""

import sys
import os
from pathlib import Path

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


class Scene05Geometric(Scene):
    """
    Scene 5: Geometric Meaning & Basis (~73 seconds)
    Connects the algebraic result from Scene 4 to geometric intuition,
    demonstrates head-to-tail vector addition, span visualization, and
    introduces the concept of a Basis.
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # ------------------------------------------------------------------
        # Audio Integration – probe multiple candidate paths gracefully
        # ------------------------------------------------------------------
        audio_paths = [
            Path("audio/scene_05.mp3"),
            Path("../audio/scene_05.mp3"),
            Path("code/audio/scene_05.mp3"),
            Path("media/audio/Scene_05.mp3"),
            Path("../media/audio/Scene_05.mp3"),
            Path("code/media/audio/Scene_05.mp3"),
        ]
        audio_file = None
        for p in audio_paths:
            if p.is_file():
                audio_file = str(p)
                break
        if audio_file:
            self.add_sound(audio_file)

        # ==================================================================
        # PART 1: RECONNECT WITH SCENE 4 RESULT  (00:00 – 00:12 | 12s)
        # Narration: "In the previous scene, we found that negative v-one
        #  minus v-two plus v-three equals zero. Let's now see what this
        #  means geometrically, using the same three vectors."
        # ==================================================================

        # --- Scene header ---
        header = Text(
            "GEOMETRIC MEANING & BASIS",
            font_size=26, weight=BOLD, color=TEXT_COLOR
        ).to_edge(UP, buff=0.4)
        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)

        # --- Coordinate plane (left half) ---
        plane = NumberPlane(
            x_range=[-0.5, 2.8, 1],
            y_range=[-0.5, 2.8, 1],
            x_length=4.8,
            y_length=4.8,
            background_line_style={
                "stroke_color": GRID_COLOR,
                "stroke_width": 1.0,
                "stroke_opacity": 0.55,
            },
            axis_config={
                "stroke_color": AXIS_COLOR,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 16,
            },
        )
        plane.to_edge(LEFT, buff=0.6).shift(DOWN * 0.2)

        # Three vectors from Scene 4
        v1_arr = create_vector_arrow(plane, [1, 0], color=COLOR_V1, stroke_width=5)
        v2_arr = create_vector_arrow(plane, [0, 1], color=COLOR_V2, stroke_width=5)
        v3_arr = create_vector_arrow(plane, [1, 1], color=COLOR_HIGHLIGHT, stroke_width=5)

        v1_lbl = MathTex(r"\mathbf{v}_1", font_size=22, color=COLOR_V1).next_to(
            plane.c2p(1, 0), DOWN + RIGHT, buff=0.1
        )
        v2_lbl = MathTex(r"\mathbf{v}_2", font_size=22, color=COLOR_V2).next_to(
            plane.c2p(0, 1), UP + LEFT, buff=0.1
        )
        v3_lbl = MathTex(r"\mathbf{v}_3", font_size=22, color=COLOR_HIGHLIGHT).next_to(
            plane.c2p(1, 1), UP + RIGHT, buff=0.1
        )

        self.play(Create(plane), run_time=1.4)
        self.play(
            GrowArrow(v1_arr), FadeIn(v1_lbl),
            GrowArrow(v2_arr), FadeIn(v2_lbl),
            GrowArrow(v3_arr), FadeIn(v3_lbl),
            run_time=2.2,
        )

        # --- Previous result (right side) ---
        result_box = RoundedRectangle(
            corner_radius=0.15, width=5.6, height=1.5,
            fill_color="#121824", fill_opacity=0.92,
            stroke_color=COLOR_V3, stroke_width=1.8,
        ).to_edge(RIGHT, buff=0.7).shift(UP * 1.2)

        result_badge = Text(
            "SCENE 4 RESULT", font_size=16, weight=BOLD, color=COLOR_V3
        ).next_to(result_box.get_top(), DOWN, buff=0.2)

        prev_eq = MathTex(
            r"-\mathbf{v}_1 - \mathbf{v}_2 + \mathbf{v}_3 = \vec{0}",
            font_size=30,
        ).move_to(result_box).shift(DOWN * 0.1)
        prev_eq.set_color_by_tex(r"\mathbf{v}_1", COLOR_V1)
        prev_eq.set_color_by_tex(r"\mathbf{v}_2", COLOR_V2)
        prev_eq.set_color_by_tex(r"\mathbf{v}_3", COLOR_HIGHLIGHT)

        result_group = VGroup(result_box, result_badge, prev_eq)

        self.play(FadeIn(result_group, shift=LEFT * 0.2), run_time=1.6)
        self.play(Indicate(prev_eq, color=COLOR_V3, scale_factor=1.06), run_time=1.5)

        # Narration: "...means geometrically, using the same three vectors."
        # Elapsed: 0.8 + 1.4 + 2.2 + 1.6 + 1.5 = 7.5s  → wait 4.5s to reach 12s
        self.wait(4.5)

        # ==================================================================
        # PART 2: REARRANGE  −v₁ − v₂ + v₃ = 0  →  v₃ = v₁ + v₂
        #         (00:12 – 00:25 | 13s)
        # ==================================================================
        step_badge = RoundedRectangle(
            corner_radius=0.12, width=4.6, height=0.55,
            fill_color="#182234", fill_opacity=0.88,
            stroke_color=COLOR_V1, stroke_width=1.5,
        ).to_edge(RIGHT, buff=0.7).shift(DOWN * 0.1)
        step_title = Text(
            "ALGEBRAIC REARRANGEMENT", font_size=16, weight=BOLD, color=COLOR_V1
        ).move_to(step_badge)
        step_header = VGroup(step_badge, step_title)

        self.play(
            FadeOut(result_group),
            FadeIn(step_header, shift=DOWN * 0.1),
            run_time=1.0,
        )

        # Show intermediate step: v₃ − v₁ − v₂ = 0  →  v₃ = v₁ + v₂
        rearrange_box = RoundedRectangle(
            corner_radius=0.15, width=5.6, height=2.8,
            fill_color="#101622", fill_opacity=0.92,
            stroke_color="#2D3B52", stroke_width=1.5,
        ).to_edge(RIGHT, buff=0.7).shift(DOWN * 1.2)

        eq_start = MathTex(
            r"-\mathbf{v}_1 - \mathbf{v}_2 + \mathbf{v}_3 = \vec{0}",
            font_size=28,
        ).next_to(rearrange_box.get_top(), DOWN, buff=0.4)
        eq_start.set_color_by_tex(r"\mathbf{v}_1", COLOR_V1)
        eq_start.set_color_by_tex(r"\mathbf{v}_2", COLOR_V2)
        eq_start.set_color_by_tex(r"\mathbf{v}_3", COLOR_HIGHLIGHT)

        arrow_down = Arrow(
            eq_start.get_bottom() + DOWN * 0.1,
            eq_start.get_bottom() + DOWN * 0.65,
            buff=0, stroke_width=2.5, color=SUBTEXT_COLOR,
            max_tip_length_to_length_ratio=0.3,
        )
        rearrange_note = Text(
            "add v₁ and v₂ to both sides", font_size=14, color=SUBTEXT_COLOR
        ).next_to(arrow_down, RIGHT, buff=0.2)

        eq_final = MathTex(
            r"\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2",
            font_size=34,
        ).next_to(arrow_down.get_end(), DOWN, buff=0.25)
        eq_final.set_color_by_tex(r"\mathbf{v}_3", COLOR_HIGHLIGHT)
        eq_final.set_color_by_tex(r"\mathbf{v}_1", COLOR_V1)
        eq_final.set_color_by_tex(r"\mathbf{v}_2", COLOR_V2)

        highlight_box = SurroundingRectangle(
            eq_final, color=COLOR_HIGHLIGHT, buff=0.14, stroke_width=1.8
        )

        self.play(Create(rearrange_box), Write(eq_start), run_time=1.8)
        self.play(
            GrowArrow(arrow_down),
            FadeIn(rearrange_note),
            run_time=1.0,
        )
        self.play(Write(eq_final), run_time=1.8)
        self.play(Create(highlight_box), run_time=0.9)

        # Indicate each term separately for color recognition
        self.play(
            Indicate(eq_final[0][0], color=COLOR_HIGHLIGHT, scale_factor=1.2),
            run_time=0.8,
        )
        self.play(
            Indicate(eq_final[0][2], color=COLOR_V1, scale_factor=1.2),
            Indicate(eq_final[0][4], color=COLOR_V2, scale_factor=1.2),
            run_time=1.0,
        )

        # Elapsed Part 2: 1.0 + 1.8 + 1.0 + 1.8 + 0.9 + 0.8 + 1.0 = 8.3s
        # Total: 12 + 8.3 = 20.3s → wait 4.7s to reach 25s
        self.wait(4.7)

        eq_right_group = VGroup(
            rearrange_box, eq_start, arrow_down, rearrange_note, eq_final, highlight_box
        )
        self.play(
            FadeOut(step_header),
            FadeOut(eq_right_group),
            run_time=0.8,
        )

        # ==================================================================
        # PART 3: HEAD-TO-TAIL GEOMETRIC CONSTRUCTION  (00:25 – 00:40 | 15s)
        # v₁ from origin, then v₂ translated to tip of v₁, v₃ resultant.
        # ==================================================================
        step2_badge = RoundedRectangle(
            corner_radius=0.12, width=4.4, height=0.55,
            fill_color="#182234", fill_opacity=0.88,
            stroke_color=COLOR_V1, stroke_width=1.5,
        ).to_edge(RIGHT, buff=0.7).shift(UP * 1.5)
        step2_title = Text(
            "GEOMETRIC VERIFICATION", font_size=16, weight=BOLD, color=COLOR_V1
        ).move_to(step2_badge)
        step2_header = VGroup(step2_badge, step2_title)
        self.play(FadeIn(step2_header, shift=DOWN * 0.1), run_time=0.6)

        # Hide v₂ and v₃ temporarily to draw step-by-step
        self.play(
            FadeOut(v2_arr), FadeOut(v2_lbl),
            FadeOut(v3_arr), FadeOut(v3_lbl),
            run_time=0.8,
        )

        # Step 1: v₁ from origin to (1,0) – already shown as v1_arr
        label1 = Text("Step 1: draw v₁ from origin", font_size=16, color=SUBTEXT_COLOR).to_edge(RIGHT, buff=0.7).shift(UP * 0.6)
        self.play(
            Indicate(v1_arr, color=COLOR_V1, scale_factor=1.1),
            FadeIn(label1),
            run_time=1.2,
        )
        self.wait(0.8)

        # Step 2: Translated v₂ from tip of v₁  → (1,0) to (1,1)
        v2_translated = Arrow(
            start=plane.c2p(1, 0),
            end=plane.c2p(1, 1),
            buff=0,
            color=COLOR_V2,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.18,
        )
        v2_trans_lbl = MathTex(r"\mathbf{v}_2", font_size=20, color=COLOR_V2).next_to(
            plane.c2p(1, 0.5), RIGHT, buff=0.12
        )
        label2 = Text("Step 2: place v₂ at tip of v₁", font_size=16, color=SUBTEXT_COLOR).to_edge(RIGHT, buff=0.7).shift(UP * 0.0)
        self.play(
            GrowArrow(v2_translated),
            FadeIn(v2_trans_lbl),
            FadeOut(label1),
            FadeIn(label2),
            run_time=1.8,
        )
        self.wait(0.6)

        # Step 3: Resultant v₃ from origin to (1,1)
        v3_result = create_vector_arrow(plane, [1, 1], color=COLOR_HIGHLIGHT, stroke_width=5)
        v3_res_lbl = MathTex(r"\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2", font_size=20, color=COLOR_HIGHLIGHT).next_to(
            plane.c2p(1, 1), UP + RIGHT, buff=0.1
        )
        label3 = Text("Step 3: resultant = v₃!", font_size=16, color=COLOR_HIGHLIGHT).to_edge(RIGHT, buff=0.7).shift(DOWN * 0.6)
        self.play(
            GrowArrow(v3_result),
            FadeIn(v3_res_lbl),
            FadeOut(label2),
            FadeIn(label3),
            run_time=1.8,
        )
        self.wait(0.6)

        # Parallelogram: dashed lines to complete the shape
        # Vertices: origin (0,0), v₁ tip (1,0), v₃ tip (1,1), v₂ tip (0,1)
        p_lines = VGroup(
            DashedLine(plane.c2p(0, 1), plane.c2p(1, 1), dash_length=0.08,
                       stroke_color=SUBTEXT_COLOR, stroke_width=1.5, stroke_opacity=0.7),
            DashedLine(plane.c2p(1, 0), plane.c2p(1, 1), dash_length=0.08,
                       stroke_color=SUBTEXT_COLOR, stroke_width=1.5, stroke_opacity=0.7),
        )
        self.play(Create(p_lines), run_time=1.0)
        self.wait(0.4)

        # Confirm resultant with Indicate
        self.play(
            Indicate(v3_result, color=COLOR_HIGHLIGHT, scale_factor=1.08),
            run_time=1.0,
        )

        # Elapsed Part 3: 0.6+0.8+1.2+0.8+1.8+0.6+1.8+0.6+1.0+0.4+1.0 = 10.6s
        # Total: 25 + 10.6 = 35.6s → wait 4.4s to reach 40s
        self.wait(4.4)

        # Clean up for Part 4
        self.play(
            FadeOut(step2_header),
            FadeOut(label3),
            FadeOut(p_lines),
            FadeOut(v2_translated), FadeOut(v2_trans_lbl),
            FadeOut(v3_res_lbl),
            run_time=0.8,
        )

        # ==================================================================
        # PART 4: SPAN VISUALIZATION – fade v₃, fill plane  (00:40 – 00:52 | 12s)
        # ==================================================================
        # Bring back original v₂ from origin, then fade v₃
        v2_arr_back = create_vector_arrow(plane, [0, 1], color=COLOR_V2, stroke_width=5)
        v2_lbl_back = MathTex(r"\mathbf{v}_2", font_size=22, color=COLOR_V2).next_to(
            plane.c2p(0, 1), UP + LEFT, buff=0.1
        )
        self.play(
            GrowArrow(v2_arr_back), FadeIn(v2_lbl_back),
            run_time=0.8,
        )

        # Fade out v₃
        self.play(
            FadeOut(v3_result),
            run_time=1.2,
        )
        self.wait(0.4)

        # Fill the plane with a translucent emerald wash to show span = ℝ²
        plane_fill = Rectangle(
            width=plane.width, height=plane.height,
            fill_color=COLOR_HIGHLIGHT, fill_opacity=0.13,
            stroke_width=0,
        ).move_to(plane.get_center())
        self.play(FadeIn(plane_fill, run_time=1.4))

        # Span label (right side)
        span_box = RoundedRectangle(
            corner_radius=0.15, width=5.6, height=1.4,
            fill_color="#121824", fill_opacity=0.92,
            stroke_color=COLOR_HIGHLIGHT, stroke_width=1.8,
        ).to_edge(RIGHT, buff=0.7).shift(UP * 1.1)
        span_eq = MathTex(
            r"\text{Span}\{\mathbf{v}_1, \mathbf{v}_2\} = \mathbb{R}^2",
            font_size=28, color=COLOR_HIGHLIGHT,
        ).move_to(span_box)
        self.play(Create(span_box), Write(span_eq), run_time=1.8)

        # Redundancy note
        redund_text = Text(
            "Removing v₃ does not change the span.",
            font_size=18, color=TEXT_COLOR,
        ).to_edge(RIGHT, buff=0.7).shift(DOWN * 0.1)
        self.play(FadeIn(redund_text, shift=UP * 0.1), run_time=1.0)
        self.play(Indicate(redund_text, color=TEXT_COLOR, scale_factor=1.03), run_time=1.0)

        # Elapsed Part 4: 0.8+0.8+1.2+0.4+1.4+1.8+1.0+1.0 = 8.4s
        # Total: 40 + 8.4 = 48.4s → wait 3.6s to reach 52s
        self.wait(3.6)

        # Clear plane area, keep v₁ and v₂ for reference small
        self.play(
            FadeOut(plane),
            FadeOut(v1_arr), FadeOut(v1_lbl),
            FadeOut(v2_arr_back), FadeOut(v2_lbl_back),
            FadeOut(plane_fill),
            FadeOut(span_box), FadeOut(span_eq),
            FadeOut(redund_text),
            FadeOut(header),
            run_time=1.4,
        )

        # ==================================================================
        # PART 5: INTRODUCE BASIS  (00:52 – 01:13 | 21s)
        # ==================================================================

        # Basis title banner
        basis_banner = RoundedRectangle(
            corner_radius=0.15, width=9.6, height=0.8,
            fill_color="#0A1830", fill_opacity=0.95,
            stroke_color=COLOR_V2, stroke_width=2.0,
        ).to_edge(UP, buff=0.4)
        basis_title = Text(
            "THE BASIS", font_size=28, weight=BOLD, color=COLOR_V2
        ).move_to(basis_banner)
        self.play(Create(basis_banner), Write(basis_title), run_time=1.5)
        self.wait(0.5)

        # Definition card
        defn_card = RoundedRectangle(
            corner_radius=0.15, width=10.0, height=1.4,
            fill_color="#101622", fill_opacity=0.9,
            stroke_color="#2D3B52", stroke_width=1.5,
        ).shift(UP * 1.5)
        defn_text = Text(
            "A basis must satisfy two conditions:",
            font_size=22, color=TEXT_COLOR,
        ).move_to(defn_card)
        self.play(Create(defn_card), Write(defn_text), run_time=1.6)

        # Condition 1: Linearly Independent
        cond1_card = RoundedRectangle(
            corner_radius=0.12, width=4.6, height=1.5,
            fill_color="#122232", fill_opacity=0.95,
            stroke_color=COLOR_V1, stroke_width=1.8,
        ).shift(LEFT * 2.6)
        cond1_num = Text("①", font_size=24, color=COLOR_V1).next_to(cond1_card.get_top(), DOWN, buff=0.2)
        cond1_text = Text("Linearly Independent", font_size=20, weight=BOLD, color=COLOR_V1).next_to(cond1_num, DOWN, buff=0.15)
        cond1_sub = Text("No vector is a\ncombination of others.", font_size=15, color=SUBTEXT_COLOR).next_to(cond1_text, DOWN, buff=0.1)
        cond1_group = VGroup(cond1_card, cond1_num, cond1_text, cond1_sub)
        self.play(FadeIn(cond1_group, shift=UP * 0.15), run_time=1.4)
        self.wait(0.4)

        # Condition 2: Spans the Space
        cond2_card = RoundedRectangle(
            corner_radius=0.12, width=4.6, height=1.5,
            fill_color="#122232", fill_opacity=0.95,
            stroke_color=COLOR_HIGHLIGHT, stroke_width=1.8,
        ).shift(RIGHT * 2.6)
        cond2_num = Text("②", font_size=24, color=COLOR_HIGHLIGHT).next_to(cond2_card.get_top(), DOWN, buff=0.2)
        cond2_text = Text("Spans the Space", font_size=20, weight=BOLD, color=COLOR_HIGHLIGHT).next_to(cond2_num, DOWN, buff=0.15)
        cond2_sub = Text("Every point in the space\ncan be reached.", font_size=15, color=SUBTEXT_COLOR).next_to(cond2_text, DOWN, buff=0.1)
        cond2_group = VGroup(cond2_card, cond2_num, cond2_text, cond2_sub)
        self.play(FadeIn(cond2_group, shift=UP * 0.15), run_time=1.4)
        self.wait(0.4)

        # Boxed conclusion formula
        conclusion_box = RoundedRectangle(
            corner_radius=0.18, width=10.0, height=1.3,
            fill_color="#0C1E12", fill_opacity=0.97,
            stroke_color=COLOR_HIGHLIGHT, stroke_width=2.5,
        ).shift(DOWN * 1.9)
        conclusion_eq = MathTex(
            r"\text{Basis} = \text{Linear Independence} + \text{Spanning}",
            font_size=28, color=COLOR_HIGHLIGHT,
        ).move_to(conclusion_box)
        conc_group = VGroup(conclusion_box, conclusion_eq)
        self.play(Create(conclusion_box), Write(conclusion_eq), run_time=2.0)
        self.play(Indicate(conclusion_eq, color=COLOR_HIGHLIGHT, scale_factor=1.04), run_time=1.2)

        # Final summary sentence
        summary = Text(
            "v₁ and v₂ are linearly independent and span ℝ² → they form a basis of ℝ².",
            font_size=18, color=TEXT_COLOR,
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), run_time=1.2)

        # Elapsed Part 5: 1.4+1.5+0.5+1.6+1.4+0.4+1.4+0.4+2.0+1.2+1.2 = 13.0s
        # Total: 52 + 1.4(plane fadeout) + 13.0 = 66.4s → wait 4.0s to reach ~70s

        self.wait(4.0)

        # Scene 6 teaser fade
        scene6_teaser = Text(
            "Next: Independence in ℝ³ & Higher Dimensions",
            font_size=18, color=SUBTEXT_COLOR,
        ).next_to(summary, UP, buff=0.2)
        self.play(FadeIn(scene6_teaser, shift=UP * 0.08), run_time=1.0)

        # Final hold to reach ~73s total
        # Total so far: ~71s → hold 2s
        self.wait(2.0)
