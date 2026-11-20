# Timeline & Synchronization Sheet — Scene 3: Geometric Intuition and Span

**Scene:** `scenes/scene_03_geometry.py` (`Scene03Geometry`)  
**Audio File:** `audio/scene_03.mp3` (`code/media/audio/Scene_03.mp3`)  
**Actual Audio Duration:** 123.76 seconds  
**Master Timeline Target:** 123.76 seconds  

---

## Sentence-Level Audio Alignment & Silence Detection

Measured silence boundaries from `silencedetect` on `audio/scene_03.mp3`:
- **0.00 – 2.79s**: *"Now that we understand the algebra,"*
- **2.79 – 3.51s**: [Pause: 0.72s]
- **3.51 – 7.62s**: *"let's explore what linear independence looks like geometrically."*
- **7.62 – 12.93s**: *"In two dimensions, we can visualize vectors as arrows starting from the origin."*
- **12.93 – 14.59s**: [Major Boundary Pause: 1.66s]
- **14.59 – 17.42s**: *"Let's compare two different pairs of vectors to see how independence and dependence shape the space they can reach."*
- **17.42 – 19.62s**: [Major Section Boundary Pause: 2.20s] $\to$ **Part 1 End: 17.4s**
- **19.62 – 27.33s**: *"First, consider two perpendicular vectors: v one at two comma zero, pointing along the x-axis, and v two at zero comma two, pointing along the y-axis."*
- **27.33 – 28.28s**: [Pause: 0.95s]
- **28.28 – 35.27s**: *"When we form a linear combination a times v one plus b times v two, we are scaling v one by a and v two by b, giving us the vector two a comma two b."*
- **35.27 – 36.07s**: [Pause: 0.80s]
- **36.07 – 41.20s**: *"By choosing different values for a and b—positive, negative, or zero—we can move horizontally by any amount and vertically by any amount."*
- **41.20 – 44.61s**: *"For example, setting both coefficients to one half gives the point one comma one."*
- **44.61 – 51.31s**: [Major Section Boundary Pause: 6.70s with sentence finish at 44.6s] $\to$ **Part 2 End: 44.6s**
- **51.31 – 55.69s**: *"The collection of all points we can reach this way is called the span of the vectors."*
- **55.69 – 61.66s**: *"Because v one and v two point in genuinely independent directions, their combinations can reach every single point in the entire two-dimensional plane."*
- **61.66 – 66.17s**: *"We write this as: the span of v one and v two equals R two."*
- **66.17 – 70.81s**: *"Two independent vectors are enough to generate the entire plane."* $\to$ **Part 3 End: 66.2s / 70.8s**
- **70.81 – 74.25s**: [Major Boundary Pause: 3.44s]
- **74.25 – 80.82s**: *"Now, let's look at a different pair: v one at two comma two, and v two at four comma four."*
- **80.82 – 83.26s**: *"Notice that v two is simply two times v one. They lie along the exact same line, y equals x."*
- **83.26 – 91.02s**: *"When we form linear combinations now, a times v one plus b times v two gives us two a plus four b comma two a plus four b. Both coordinates are always identical."*
- **91.02 – 96.98s**: *"No matter what scalars we choose, we are trapped along the line y equals x. We cannot move off this line into the rest of the plane."* $\to$ **Part 4 End: 93.5s / 96.5s**
- **96.98 – 99.74s**: [Major Boundary Pause: 2.76s]
- **99.74 – 105.80s**: *"Compare these two situations. On the left, our two vectors point in different directions and span the entire two-dimensional plane."*
- **105.80 – 111.83s**: *"On the right, because our second vector was just a multiple of the first, it gave us no new direction. It is redundant. The two vectors span only a one-dimensional line."* $\to$ **Part 5 End: 112.5s**
- **112.88 – 120.07s**: *"This is the geometric essence of linear independence: independent vectors introduce genuinely new directions of movement, while dependent vectors introduce redundancy."*
- **120.07 – 123.76s**: *"Next, let's translate this geometric insight back into algebra with a complete numerical test."* $\to$ **Part 6 End: 123.76s**

---

## Detailed Animation Keyframe Synchronization

| Timestamp Range | Segment Duration | Visual Action | Manim Animation / Technique |
| :--- | :--- | :--- | :--- |
| **00:00 – 00:17.4** | 17.4s | • Dark background (`#0C1017`).<br>• Section banner: **GEOMETRIC INTUITION**.<br>• Introduce 2D coordinate plane with subtle grid lines.<br>• Subtitle: *"Visualizing Vectors & the Concept of Span in $\mathbb{R}^2$"*.<br>• Preview comparison badges: Independent vs. Dependent. | `FadeIn(title)` (1.2s)<br>`Create(plane)` (1.8s)<br>`FadeIn(subtitle)` (1.2s)<br>`FadeIn(comparison_preview)` (1.5s)<br>`wait(11.7s)` |
| **00:17.4 – 00:44.6** | 27.2s | • Focus on 2D plane on left.<br>• Draw $\mathbf{v}_1 = (2,0)$ in cyan (`#45C9E8`) along $x$-axis.<br>• Draw $\mathbf{v}_2 = (0,2)$ in yellow (`#F4B942`) along $y$-axis.<br>• Perpendicular right-angle symbol between $\mathbf{v}_1$ and $\mathbf{v}_2$.<br>• Equation panel:<br>&nbsp;&nbsp;$a\mathbf{v}_1 + b\mathbf{v}_2 = a(2,0) + b(0,2) = (2a, 2b)$<br>• Interactive scaling animation: show positive, negative, and zero multiples reaching quadrants.<br>• Worked example: $a = \frac{1}{2}, b = \frac{1}{2} \implies \frac{1}{2}\mathbf{v}_1 + \frac{1}{2}\mathbf{v}_2 = (1,1)$.<br>• Highlight point $(1,1)$ with coordinate dot and dashed lines. | `GrowArrow(v1)` + `Write(v1_label)` (1.2s)<br>`GrowArrow(v2)` + `Write(v2_label)` (1.2s)<br>`Create(right_angle)` (0.8s)<br>`Write(combo_eq)` (2.2s)<br>`Animate(scaling_arrows)` (3.5s)<br>`Write(worked_example)` (2.0s)<br>`FadeIn(point_dot)` + `Create(dashed_proj)` (1.5s)<br>`wait(14.8s)` |
| **00:44.6 – 01:06.7** | 22.1s | • Introduce big concept card:<br>&nbsp;&nbsp;**SPAN = ALL POSSIBLE LINEAR COMBINATIONS**<br>• Continuous coverage animation: 2D plane fills with a glowing cyan/blue translucent overlay ($[-4,4] \times [-3,3]$).<br>• Formal mathematical statement:<br>&nbsp;&nbsp;$\text{Span}\{\mathbf{v}_1, \mathbf{v}_2\} = \mathbb{R}^2$<br>• Emphasize badge: **TWO INDEPENDENT DIRECTIONS**.<br>• Show that neither vector is a scalar multiple of the other ($\mathbf{v}_1 \neq k\mathbf{v}_2$). | `FadeIn(span_banner)` (1.4s)<br>`FadeIn(plane_fill_overlay)` (2.0s)<br>`Write(span_math_r2)` (1.6s)<br>`FadeIn(independent_badge)` (1.2s)<br>`wait(15.9s)` |
| **01:06.7 – 01:33.3** | 26.6s | • Clear previous vectors and overlay.<br>• Introduce dependent pair:<br>&nbsp;&nbsp;$\mathbf{v}_1 = (2,2)$ (cyan `#45C9E8`)<br>&nbsp;&nbsp;$\mathbf{v}_2 = (4,4)$ (coral `#F07878`, exactly twice as long)<br>• Display relationship: $\mathbf{v}_2 = 2\mathbf{v}_1$.<br>• Highlight the line $y = x$ passing through both vectors.<br>• Equation panel:<br>&nbsp;&nbsp;$a\mathbf{v}_1 + b\mathbf{v}_2 = a(2,2) + b(4,4) = (2a+4b, 2a+4b)$<br>• Emphasize: coordinates are always identical $(t, t)$.<br>• Show vector addition trapped on line $y=x$; demonstrate off-line points (e.g., $(0,2)$) are unreachable with a red cross ✗. | `GrowArrow(v1_diag)` (1.2s)<br>`GrowArrow(v2_diag)` (1.4s)<br>`Write(multiple_rel)` (1.2s)<br>`Create(line_yx)` (1.2s)<br>`Write(dependent_combo)` (2.4s)<br>`Animate(trapped_point)` (3.0s)<br>`FadeIn(unreachable_cross)` (1.4s)<br>`wait(14.8s)` |
| **01:33.3 – 01:56.5** | 23.2s | • Dual split-screen side-by-side comparison:<br>• **LEFT SIDE: INDEPENDENT**<br>&nbsp;&nbsp;$\mathbf{v}_1=(2,0), \mathbf{v}_2=(0,2)$<br>&nbsp;&nbsp;$\text{Span} = \text{Entire } \mathbb{R}^2$ (shaded 2D plane)<br>&nbsp;&nbsp;Two independent directions.<br>• **RIGHT SIDE: DEPENDENT**<br>&nbsp;&nbsp;$\mathbf{v}_1=(2,2), \mathbf{v}_2=(4,4)$<br>&nbsp;&nbsp;$\text{Span} = \text{Line } y = x$ (single line)<br>&nbsp;&nbsp;$\mathbf{v}_2$ is redundant.<br>• Highlight contrast: 2D area vs. 1D line collapse. | `Create(split_divider)` (0.8s)<br>`FadeIn(left_compare_group)` (1.8s)<br>`FadeIn(right_compare_group)` (1.8s)<br>`Indicate(redundant_badge)` (1.5s)<br>`wait(17.3s)` |
| **01:56.5 – 02:03.8** | 7.3s | • Smooth fade of comparison cards.<br>• Transition title:<br>&nbsp;&nbsp;**FROM GEOMETRY TO ALGEBRA**<br>• Subtitle: *"Testing Linear Independence Systematically"* (highlight green `#4CCB91`).<br>• Hold on clean transition-ready frame for Scene 4. | `FadeOut(compare_groups)` (1.2s)<br>`Write(transition_title)` (1.6s)<br>`FadeIn(transition_subtitle)` (1.0s)<br>`wait(3.5s)` (reaches 123.76s exactly) |
