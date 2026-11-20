# Timeline & Synchronization Sheet — Scene 5: Geometric Meaning & Basis

**Scene:** `scenes/scene_05_geometric.py` (`Scene05Geometric`)
**Audio File:** `audio/scene_05.mp3`
**Target Duration:** ~73 seconds

---

## Provisional Sentence-Level Timing

| Timestamp Range | Narration Sentence | Animation Cue |
| :--- | :--- | :--- |
| 00:00–00:04 | "In the previous scene, we found that..." | Title fades in; coordinate plane + 3 vectors appear |
| 00:04–00:12 | "...negative v-one minus v-two plus v-three equals zero." | Equation `−v₁ − v₂ + v₃ = 0` appears and highlights |
| 00:12–00:19 | "Rearranging this equation, we get v-three equals v-one plus v-two." | Transform equation to `v₃ = v₁ + v₂` |
| 00:19–00:25 | "In other words, v-three is the sum of the other two vectors." | Highlight `v₃` (emerald), hold on rearranged form |
| 00:25–00:32 | "We can verify this geometrically using head-to-tail addition." | Return to plane; `v₁` from origin |
| 00:32–00:37 | "Start with v-one from the origin. Then place v-two at the tip of v-one." | Translated `v₂` drawn from tip of `v₁` |
| 00:37–00:40 | "The resultant arrow...is exactly v-three." | `v₃` drawn from origin; parallelogram dashed outline |
| 00:40–00:46 | "Now, what happens if we remove v-three from our set?" | `v₃` fades out |
| 00:46–00:52 | "The span of v-one and v-two alone covers every point in the entire two-dimensional plane." | Animated plane fill; `Span{v₁,v₂} = ℝ²` appears |
| 00:52–01:00 | "This brings us to one of the most important concepts...the basis." | Transition to algebraic workspace; basis title |
| 01:00–01:06 | "A basis must satisfy two conditions: linearly independent, and spanning." | Two condition cards appear sequentially |
| 01:06–01:13 | "v-one and v-two satisfy both conditions...a basis of R-two." | Boxed conclusion `Basis = Ind. + Spanning`; teaser to Scene 6 |

---

## Keyframe Table

| Timestamp | Segment | Visual Action | Manim Technique |
| :--- | :--- | :--- | :--- |
| 00:00 | Part 1 Start | Dark background + scene title | `FadeIn(header)` |
| 00:01 | Part 1 | Coordinate plane creation | `Create(plane)` |
| 00:02 | Part 1 | Draw v₁, v₂, v₃ with labels | `GrowArrow` × 3 + `Write(labels)` |
| 00:04 | Part 1 | Show `−v₁ − v₂ + v₃ = 0` | `Write(prev_result_eq)` |
| 00:08 | Part 1 | Indicate the equation | `Indicate(prev_result_eq)` |
| 00:12 | Part 2 | Transform to `v₃ = v₁ + v₂` | `TransformMatchingTex` |
| 00:19 | Part 2 | Highlight v₃ emerald, v₁ cyan, v₂ amber | `Indicate` each |
| 00:25 | Part 3 | Reset plane with just v₁ | `FadeOut(eq_group)` |
| 00:30 | Part 3 | Translate v₂ to tip of v₁ | `Arrow` from `plane.c2p(1,0)` to `plane.c2p(1,1)` |
| 00:35 | Part 3 | Draw v₃ resultant | `GrowArrow(v3_arrow)` |
| 00:37 | Part 3 | Show parallelogram outline | `Create(dashed_rect)` |
| 00:40 | Part 4 | FadeOut v₃ | `FadeOut(v3_arrow, v3_lbl)` |
| 00:44 | Part 4 | Fill entire plane with color gradient | `FadeIn(plane_fill)` |
| 00:47 | Part 4 | Show `Span{v₁,v₂} = ℝ²` | `Write(span_eq)` |
| 00:50 | Part 4 | Show "Removing v₃ does not change the span" | `FadeIn(redundancy_note)` |
| 00:52 | Part 5 | Transition to concept workspace | `FadeOut(plane_group)` |
| 00:55 | Part 5 | Show "BASIS" title + two conditions | `Write(basis_title)` |
| 01:00 | Part 5 | Condition 1: Linearly Independent | `FadeIn(cond1)` |
| 01:03 | Part 5 | Condition 2: Spans the Space | `FadeIn(cond2)` |
| 01:06 | Part 5 | Boxed conclusion | `Create(box)` + `Write(conclusion)` |
| 01:10 | Part 5 | Scene 6 teaser fade | `FadeIn(scene6_teaser)` |
| 01:13 | End | Hold clean final frame | `self.wait()` |
