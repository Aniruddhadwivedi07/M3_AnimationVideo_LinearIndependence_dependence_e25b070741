"""
Scene 6: Summary, Recap & Credits
College-level Linear Algebra Visual Animation — FINAL SCENE
Synchronized with external voiceover: audio/scene_06.mp3 (26.16 seconds).

Master Timeline (from silencedetect):
  - 00:00 – 00:08.5  (8.5s)  : Linear Independence recap — equation + trivial solution
  - 00:08.5 – 00:16.9 (8.4s) : Linear Dependence recap — nontrivial solution + redundancy
  - 00:16.9 – 00:24.6 (7.7s) : Basis = Independence + Spanning
  - 00:24.6 – 00:26.16 (1.6s): "Thank you" close + credits card fade-in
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
    get_base_plane,
    create_vector_arrow,
)


class Scene06Summary(Scene):
    """
    Final scene: 3-panel recap + closing credits.
    Duration: 26.16 seconds synchronized to audio/scene_06.mp3.
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # ------------------------------------------------------------------
        # Audio
        # ------------------------------------------------------------------
        audio_paths = [
            Path("audio/scene_06.mp3"),
            Path("../audio/scene_06.mp3"),
            Path("code/audio/scene_06.mp3"),
            Path("media/audio/Scene_06.mp3"),
            Path("../media/audio/Scene_06.mp3"),
            Path("code/media/audio/Scene_06.mp3"),
        ]
        audio_file = None
        for p in audio_paths:
            if p.is_file():
                audio_file = str(p)
                break
        if audio_file:
            self.add_sound(audio_file)

        # ==================================================================
        # PART 1: LINEAR INDEPENDENCE  (00:00 – 00:08.5 | 8.5s)
        # Narration: "A set of vectors is linearly independent if the only
        # solution to c₁v₁ + ... + cₙvₙ = 0 is the trivial one."
        # Silence boundary: 1.0s (brief pause), 8.54s (major section break)
        # ==================================================================

        # Thin top bar accent
        top_bar = Rectangle(
            width=config.frame_width, height=0.06,
            fill_color=COLOR_V1, fill_opacity=1, stroke_width=0
        ).to_edge(UP, buff=0)
        self.add(top_bar)

        # Main section title
        indep_title = Text(
            "LINEAR INDEPENDENCE",
            font_size=34, weight=BOLD, color=COLOR_V1,
        ).shift(UP * 2.4)

        # Central equation
        indep_eq = MathTex(
            r"c_1\mathbf{v}_1 + \cdots + c_n\mathbf{v}_n = \vec{0}",
            font_size=34,
        ).shift(UP * 1.1)
        indep_eq.set_color_by_tex(r"c_", COLOR_V2)

        # Trivial solution condition
        trivial_box = RoundedRectangle(
            corner_radius=0.12, width=6.0, height=0.8,
            fill_color="#112234", fill_opacity=0.95,
            stroke_color=COLOR_V1, stroke_width=1.8,
        ).shift(UP * 0.0)
        trivial_text = MathTex(
            r"\Rightarrow \text{ only trivial solution: } c_1 = c_2 = \cdots = c_n = 0",
            font_size=22, color=TEXT_COLOR,
        ).move_to(trivial_box)

        # Key insight
        indep_insight = Text(
            "No vector can be built from the others.",
            font_size=20, color=SUBTEXT_COLOR,
        ).shift(DOWN * 0.95)

        self.play(FadeIn(indep_title, shift=DOWN * 0.15), run_time=0.9)
        self.play(Write(indep_eq), run_time=1.4)
        self.play(Create(trivial_box), Write(trivial_text), run_time=1.6)
        self.play(FadeIn(indep_insight, shift=UP * 0.1), run_time=0.9)
        # Highlight all zero condition
        self.play(
            Indicate(trivial_text, color=COLOR_V1, scale_factor=1.04),
            run_time=1.2,
        )
        # Elapsed: 0.9+1.4+1.6+0.9+1.2 = 6.0s → wait 2.5s to reach 8.5s
        self.wait(2.5)

        part1_group = VGroup(indep_title, indep_eq, trivial_box, trivial_text, indep_insight)
        self.play(FadeOut(part1_group), run_time=0.5)

        # ==================================================================
        # PART 2: LINEAR DEPENDENCE  (00:08.5 – 00:16.9 | 8.4s)
        # Narration: "They are linearly dependent if a nontrivial solution
        # exists — meaning at least one vector is redundant."
        # Silence boundary: 16.93s (major section break)
        # ==================================================================

        dep_title = Text(
            "LINEAR DEPENDENCE",
            font_size=34, weight=BOLD, color=COLOR_V3,
        ).shift(UP * 2.4)

        dep_eq = MathTex(
            r"\text{Nontrivial solution exists: } (c_1,\ldots,c_n) \neq \mathbf{0}",
            font_size=26, color=TEXT_COLOR,
        ).shift(UP * 1.2)

        # Small geometric visual: v3 = v1 + v2 illustration
        mini_plane = NumberPlane(
            x_range=[-0.2, 2.0, 1], y_range=[-0.2, 2.0, 1],
            x_length=2.6, y_length=2.6,
            background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 0.8, "stroke_opacity": 0.5},
            axis_config={"stroke_color": AXIS_COLOR, "stroke_width": 1.5, "include_numbers": False},
        ).shift(LEFT * 3.0 + DOWN * 0.6)

        mv1 = create_vector_arrow(mini_plane, [1, 0], color=COLOR_V1, stroke_width=4)
        mv2 = create_vector_arrow(mini_plane, [0, 1], color=COLOR_V2, stroke_width=4)
        mv3 = create_vector_arrow(mini_plane, [1, 1], color=COLOR_HIGHLIGHT, stroke_width=4)
        mv2t = Arrow(
            start=mini_plane.c2p(1, 0), end=mini_plane.c2p(1, 1),
            buff=0, color=COLOR_V2, stroke_width=3,
            max_tip_length_to_length_ratio=0.2,
        )
        mv1_lbl = MathTex(r"\mathbf{v}_1", font_size=16, color=COLOR_V1).next_to(mini_plane.c2p(1, 0), DOWN, buff=0.1)
        mv2_lbl = MathTex(r"\mathbf{v}_2", font_size=16, color=COLOR_V2).next_to(mini_plane.c2p(0, 1), LEFT, buff=0.1)
        mv3_lbl = MathTex(r"\mathbf{v}_3", font_size=16, color=COLOR_HIGHLIGHT).next_to(mini_plane.c2p(1, 1), UP + RIGHT, buff=0.08)
        mini_eq_lbl = MathTex(r"\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2", font_size=18, color=COLOR_HIGHLIGHT).next_to(mini_plane, DOWN, buff=0.15)

        # Redundancy callout (right side)
        redund_box = RoundedRectangle(
            corner_radius=0.12, width=5.4, height=1.6,
            fill_color="#200C0C", fill_opacity=0.9,
            stroke_color=COLOR_V3, stroke_width=1.8,
        ).shift(RIGHT * 2.0 + DOWN * 0.6)
        redund_text = Text(
            "At least one vector\nis redundant.",
            font_size=22, weight=BOLD, color=COLOR_V3,
        ).move_to(redund_box)

        self.play(FadeIn(dep_title, shift=DOWN * 0.15), run_time=0.9)
        self.play(Write(dep_eq), run_time=1.4)
        self.play(
            Create(mini_plane),
            GrowArrow(mv1), FadeIn(mv1_lbl),
            GrowArrow(mv2), FadeIn(mv2_lbl),
            run_time=1.4,
        )
        self.play(
            GrowArrow(mv3), FadeIn(mv3_lbl),
            GrowArrow(mv2t),
            FadeIn(mini_eq_lbl),
            run_time=1.4,
        )
        self.play(FadeIn(redund_box), Write(redund_text), run_time=1.2)
        # Elapsed Part 2: 0.5(fadeout)+0.9+1.4+1.4+1.4+1.2 = 6.8s → wait 1.6s to reach 16.9s
        self.wait(1.6)

        part2_group = VGroup(
            dep_title, dep_eq,
            mini_plane, mv1, mv2, mv3, mv2t,
            mv1_lbl, mv2_lbl, mv3_lbl, mini_eq_lbl,
            redund_box, redund_text,
        )
        self.play(FadeOut(part2_group), run_time=0.5)

        # ==================================================================
        # PART 3: BASIS  (00:16.9 – 00:24.6 | 7.7s)
        # Narration: "And a basis is a set of vectors that is both linearly
        # independent and spans the entire space."
        # Silences: 16.93–17.48s (brief), 18.12–18.46s (brief)
        # ==================================================================

        basis_title = Text(
            "BASIS",
            font_size=38, weight=BOLD, color=COLOR_HIGHLIGHT,
        ).shift(UP * 2.4)

        # Boxed formula
        formula_box = RoundedRectangle(
            corner_radius=0.18, width=9.2, height=1.2,
            fill_color="#0C1E12", fill_opacity=0.97,
            stroke_color=COLOR_HIGHLIGHT, stroke_width=2.4,
        ).shift(UP * 1.2)
        basis_formula = MathTex(
            r"\text{Basis} = \text{Independence} + \text{Spanning}",
            font_size=32, color=COLOR_HIGHLIGHT,
        ).move_to(formula_box)

        # Two condition cards side by side
        cond1_card = RoundedRectangle(
            corner_radius=0.12, width=4.4, height=1.4,
            fill_color="#122232", fill_opacity=0.95,
            stroke_color=COLOR_V1, stroke_width=1.6,
        ).shift(LEFT * 2.6 + DOWN * 0.4)
        cond1_lbl = Text("① Linearly Independent", font_size=19, weight=BOLD, color=COLOR_V1).move_to(cond1_card)

        cond2_card = RoundedRectangle(
            corner_radius=0.12, width=4.4, height=1.4,
            fill_color="#122232", fill_opacity=0.95,
            stroke_color=COLOR_HIGHLIGHT, stroke_width=1.6,
        ).shift(RIGHT * 2.6 + DOWN * 0.4)
        cond2_lbl = Text("② Spans the Space", font_size=19, weight=BOLD, color=COLOR_HIGHLIGHT).move_to(cond2_card)

        # Conclusion
        basis_conc = Text(
            "v₁ = (1,0) and v₂ = (0,1) form the standard basis of ℝ².",
            font_size=18, color=SUBTEXT_COLOR,
        ).shift(DOWN * 1.75)

        self.play(FadeIn(basis_title, shift=DOWN * 0.15), run_time=0.8)
        self.play(Create(formula_box), Write(basis_formula), run_time=1.6)
        self.play(
            FadeIn(cond1_card), Write(cond1_lbl),
            FadeIn(cond2_card), Write(cond2_lbl),
            run_time=1.4,
        )
        self.play(
            Indicate(basis_formula, color=COLOR_HIGHLIGHT, scale_factor=1.04),
            run_time=1.0,
        )
        self.play(FadeIn(basis_conc, shift=UP * 0.08), run_time=0.9)
        # Elapsed Part 3: 0.5+0.8+1.6+1.4+1.0+0.9 = 6.2s → wait 1.5s to reach 24.6s
        self.wait(1.5)

        part3_group = VGroup(basis_title, formula_box, basis_formula, cond1_card, cond1_lbl, cond2_card, cond2_lbl, basis_conc)
        self.play(FadeOut(part3_group), FadeOut(top_bar), run_time=0.8)

        # ==================================================================
        # PART 4: THANK YOU + CREDITS  (00:24.6 – 00:26.16 + hold | ~5s)
        # Narration ends at ~24.6s; credits display over final silence + hold.
        # ==================================================================

        # "Thank you" message
        thanks = Text(
            "Thank you for watching.",
            font_size=32, weight=BOLD, color=TEXT_COLOR,
        ).shift(UP * 1.4)
        series_lbl = Text(
            "Linear Independence & Dependence — Complete",
            font_size=18, color=SUBTEXT_COLOR,
        ).next_to(thanks, DOWN, buff=0.3)

        self.play(FadeIn(thanks, shift=DOWN * 0.1), FadeIn(series_lbl), run_time=1.0)

        # Credits card (compact, below thank-you)
        credits_card = RoundedRectangle(
            corner_radius=0.15, width=10.8, height=3.4,
            fill_color="#080E18", fill_opacity=0.97,
            stroke_color="#2D3748", stroke_width=1.2,
        ).shift(DOWN * 1.2)

        # Build credits text as a VGroup of lines
        def cline(txt, size=15, color=SUBTEXT_COLOR, weight=NORMAL):
            return Text(txt, font_size=size, color=color, weight=weight)

        ref_hdr     = cline("References", 16, TEXT_COLOR, BOLD)
        ref1        = cline("• Course lecture notes & standard Linear Algebra textbook", 14)
        tools_hdr   = cline("Tools & AI Disclosure", 16, TEXT_COLOR, BOLD)
        tools1      = cline("• Manim Community Edition — mathematical animations", 14)
        tools2      = cline("• ChatGPT — scripting and explanation assistance", 14)
        tools3      = cline("• Google Antigravity — coding assistance", 14)
        tools4      = cline("• ElevenLabs — AI voice generation", 14)

        credits_lines = VGroup(
            ref_hdr, ref1,
            tools_hdr, tools1, tools2, tools3, tools4,
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(credits_card)

        self.play(
            FadeIn(credits_card),
            FadeIn(credits_lines, shift=UP * 0.08),
            run_time=1.2,
        )

        # Hold for readability — narration has ended, credits visible
        self.wait(3.0)

        # Final full fade-out
        self.play(
            FadeOut(thanks), FadeOut(series_lbl),
            FadeOut(credits_card), FadeOut(credits_lines),
            run_time=1.5,
        )
        self.wait(0.5)
