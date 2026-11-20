# Timeline & Synchronization Sheet — Scene 2: Understanding the Definition

**Scene:** `scenes/scene_02_definition.py` (`Scene02Definition`)  
**Audio File:** `audio/scene_02.mp3` (`code/media/audio/Scene_02.mp3`)  
**Actual Audio Duration:** 52.08 seconds  
**Master Timeline Target:** 52.08 – 52.7 seconds  

---

## Sentence-Level Audio Alignment & Silence Detection

Measured silence boundaries from `silencedetect` on `audio/scene_02.mp3`:
- **0.00 – 4.77s**: *"To understand these concepts mathematically, let's begin with a general equation."*
- **4.77 – 5.80s**: [Pause: 1.03s]
- **5.80 – 12.07s**: *"A linear combination is formed by multiplying vectors by scalar numbers and then adding the results."*
- **12.07 – 13.58s**: [Major Boundary Pause: 1.51s]
- **13.58 – 18.02s**: *"We represent this using coefficients c one, c two, and so on,"*
- **18.02 – 18.48s**: [Pause: 0.46s]
- **18.48 – 20.75s**: *"multiplied by their corresponding vectors."*
- **20.75 – 21.69s**: [Pause: 0.94s]
- **21.69 – 25.77s**: *"Our goal is to find when this combination equals the zero vector."*
- **25.77 – 26.91s**: [Major Boundary Pause: 1.14s]
- **26.91 – 31.45s**: *"Notice that setting every coefficient to zero always gives us a solution."*
- **31.45 – 32.23s**: [Pause: 0.78s]
- **32.23 – 34.47s**: *"This is called the trivial solution."*
- **34.47 – 35.09s**: [Pause: 0.62s]
- **35.09 – 37.31s**: *"It exists for every set of vectors."*
- **37.31 – 38.35s**: [Major Boundary Pause: 1.04s]
- **38.35 – 43.71s**: *"If this is the only possible solution, the vectors are linearly independent."*
- **43.71 – 44.49s**: [Pause: 0.78s]
- **44.49 – 49.07s**: *"But if another solution exists, where at least one coefficient is nonzero,"*
- **49.07 – 49.61s**: [Pause: 0.54s]
- **49.61 – 52.08s**: *"the vectors are linearly dependent."*

---

## Detailed Animation Keyframe Synchronization

| Timestamp Range | Segment Duration | Narration Phrase | Visual Action | Manim Animation / Technique | Intentional Pause / Transition |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **00:00 – 00:13.0** | 13.0s | *"To understand these concepts mathematically, let's begin with a general equation. A linear combination is formed by multiplying vectors by scalar numbers and then adding the results."* | • Dark background (`#0C1017`).<br>• Section banner: *"THE HOMOGENEOUS VECTOR EQUATION"*<br>• Display general equation prominently:<br>&nbsp;&nbsp;$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_n\mathbf{v}_n = \mathbf{0}$<br>• Color-code scalar coefficients $c_i$ in Amber (`#F4B942`) and vectors $\mathbf{v}_i$ in Cyan (`#45C9E8`).<br>• Introduce concept card: *"Linear Combination = Scalar Scaling + Vector Addition"*. | `FadeIn(header)` (1.0s)<br>`Write(general_eq)` (2.2s)<br>`Transform(general_eq, color_coded_eq)` (1.2s)<br>`Create(legend_box)` (1.5s)<br>`wait(7.1s)` | Aligns with natural sentence pause at $12.07\text{s}$ – $13.58\text{s}$. Scalars and vectors clearly separated. |
| **00:13.0 – 00:26.5** | 13.5s | *"We represent this using coefficients c one, c two, and so on, multiplied by their corresponding vectors. Our goal is to find when this combination equals the zero vector."* | • Emphasize coefficients $c_1, c_2, \dots, c_n$ with gold halos.<br>• Group left-hand terms into a brace labeled *"Linear Combination"*.<br>• Highlight the right-hand side zero vector $\mathbf{0}$ with emerald pulse.<br>• Display definition label: *"The Zero Vector: All Components Zero"*. | `Indicate(scalars)` (1.5s)<br>`Create(brace_lhs)` + `Write(brace_label)` (1.4s)<br>`Circumscribe(zero_vec)` (1.5s)<br>`FadeIn(zero_card)` (1.0s)<br>`wait(8.1s)` | Cleans up before $26.0\text{s}$. Emphasizes that this equation investigates *when* combinations collapse to $\mathbf{0}$. |
| **00:26.5 – 00:38.0** | 11.5s | *"Notice that setting every coefficient to zero always gives us a solution. This is called the trivial solution. It exists for every set of vectors."* | • Smoothly transform coefficients to zero:<br>&nbsp;&nbsp;$c_1 = 0, \; c_2 = 0, \; \dots, \; c_n = 0$<br>• Substitute into equation:<br>&nbsp;&nbsp;$0\mathbf{v}_1 + 0\mathbf{v}_2 + \dots + 0\mathbf{v}_n = \mathbf{0}$<br>• Prominent badge: **TRIVIAL SOLUTION** in Emerald Green (`#4CCB91`).<br>• Sub-note: *"Always satisfies the equation for ANY set of vectors."* | `Transform(coefficients, zeros)` (1.4s)<br>`Transform(equation, substituted_eq)` (1.5s)<br>`FadeIn(trivial_banner)` (1.2s)<br>`wait(7.4s)` | Aligns with major pause at $37.31\text{s}$ – $38.35\text{s}$. Visually reinforces that $0\mathbf{v} = \mathbf{0}$ holds universally. |
| **00:38.0 – 00:52.5** | 14.5s | *"If this is the only possible solution, the vectors are linearly independent. But if another solution exists, where at least one coefficient is nonzero, the vectors are linearly dependent."* | • Split workspace into two clean side-by-side cards with dividing rule.<br>• **LEFT SIDE (Cyan/Emerald)**:<br>&nbsp;&nbsp;**LINEARLY INDEPENDENT**<br>&nbsp;&nbsp;*Only* the trivial solution exists:<br>&nbsp;&nbsp;$c_1 = c_2 = \dots = c_n = 0$<br>• **RIGHT SIDE (Amber/Coral)**:<br>&nbsp;&nbsp;**LINEARLY DEPENDENT**<br>&nbsp;&nbsp;A *nontrivial* solution exists:<br>&nbsp;&nbsp;At least one $c_i \neq 0$<br>• Highlight keywords **ONLY** and **AT LEAST ONE**.<br>• Hold on final comparative frame until $52.08\text{s}$. | `FadeOut(middle_elements)` (1.0s)<br>`Create(dividing_line)` (0.8s)<br>`FadeIn(left_panel)` (1.4s)<br>`FadeIn(right_panel)` (1.4s)<br>`Indicate(keywords)` (1.2s)<br>`wait(8.7s)` | Perfect visual hold on the two canonical definitions. Transition ready for Scene 3. |
