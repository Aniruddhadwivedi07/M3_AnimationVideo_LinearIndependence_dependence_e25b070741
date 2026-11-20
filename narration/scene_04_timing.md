# Timeline & Synchronization Sheet — Scene 4: Complete Worked Example

**Scene:** `scenes/scene_04_example.py` (`Scene04Example`)  
**Audio File:** `audio/scene_04.mp3` (`code/media/audio/Scene_04.mp3`)  
**Actual Audio Duration:** 111.68 seconds (~1:52)  
**Master Timeline Target:** 111.68 seconds  

---

## Sentence-Level Audio Alignment & Silence Detection

Measured acoustic silence boundaries from `silencedetect` on `audio/scene_04.mp3`:
- **0.00 – 4.79s**: *"Now, let's work through a complete example step by step to test for linear independence algebraically."*
- **4.79 – 5.42s**: [Pause: 0.63s]
- **5.42 – 8.04s**: *"Consider three vectors in R two:"*
- **8.04 – 8.53s**: [Pause: 0.49s]
- **8.53 – 9.31s**: *"v one equals one comma zero,"*
- **9.31 – 9.77s**: [Pause: 0.46s]
- **9.77 – 11.97s**: *"v two equals zero comma one, and v three equals one comma one."*
- **11.97 – 12.48s**: [Pause: 0.51s]
- **12.48 – 17.80s**: *"Are these vectors linearly independent, or are they linearly dependent?"*
- **17.80 – 22.20s**: [Major Transition Pause: 4.40s with boundary at 22.2s] $\to$ **Part 1 End: 22.2s**
- **22.20 – 27.70s**: *"To find out, we set up the vector equation:"*
- **27.70 – 34.73s**: *"c one times v one, plus c two times v two, plus c three times v three, equals the zero vector."*
- **34.73 – 35.24s**: [Pause: 0.50s]
- **35.24 – 40.04s**: *"Here, c one, c two, and c three are unknown scalars that we need to determine."*
- **40.04 – 42.58s**: [Major Boundary Pause: 2.54s] $\to$ **Part 2 End: 41.5s**
- **42.58 – 52.21s**: *"Substituting our vectors into this equation gives: c one times one zero, plus c two times zero one, plus c three times one one, equals zero zero."*
- **52.21 – 52.83s**: [Pause: 0.62s]
- **52.83 – 56.44s**: *"Multiplying the scalars into each vector and combining the components,"*
- **56.44 – 62.23s**: *"we get the single vector equation: c one plus c three on top, and c two plus c three on the bottom, equals zero zero."*
- **62.23 – 62.80s**: [Major Boundary Pause: 0.57s] $\to$ **Part 3 End: 57.0s – 62.5s**
- **62.80 – 68.06s**: *"For two vectors to be equal, their corresponding components must match."*
- **68.06 – 71.18s**: *"This gives us a system of two equations: c one plus c three equals zero, and c two plus c three equals zero."*
- **71.18 – 76.69s**: *"Notice that we have two equations but three unknowns, which means we have a free variable."*
- **76.69 – 77.26s**: [Major Boundary Pause: 0.57s] $\to$ **Part 4 End: 71.0s – 76.8s**
- **77.26 – 80.04s**: *"Let's choose c three equals one."*
- **80.04 – 83.26s**: *"From the first equation, c one plus one equals zero, which means c one equals negative one."*
- **83.26 – 87.25s**: *"From the second equation, c two plus one equals zero, giving c two equals negative one."*
- **87.25 – 87.75s**: [Major Boundary Pause: 0.50s] $\to$ **Part 5 End: 87.5s**
- **87.75 – 95.57s**: *"We have found a solution: c one equals negative one, c two equals negative one, and c three equals one. These coefficients are not all zero."*
- **95.57 – 98.37s**: *"In fact, negative v one minus v two plus v three equals zero."*
- **98.37 – 100.96s**: *"Because a nontrivial solution exists, these three vectors are linearly dependent."*
- **100.96 – 111.68s**: *"In the next scene, we will explore the geometric meaning behind this algebraic result."* $\to$ **Part 6 End: 111.68s**

---

## Detailed Animation Keyframe Synchronization

| Timestamp Range | Segment Duration | Visual Action | Manim Animation / Technique |
| :--- | :--- | :--- | :--- |
| **00:00 – 00:22.2** | 22.2s | • Dark background (`#0C1017`).<br>• Title banner: **TESTING LINEAR DEPENDENCE**.<br>• Clean 2D coordinate plane on left.<br>• Display three vectors:<br>&nbsp;&nbsp;$\mathbf{v}_1 = \begin{bmatrix}1\\0\end{bmatrix}$ (Cyan `#45C9E8`)<br>&nbsp;&nbsp;$\mathbf{v}_2 = \begin{bmatrix}0\\1\end{bmatrix}$ (Amber `#F4B942`)<br>&nbsp;&nbsp;$\mathbf{v}_3 = \begin{bmatrix}1\\1\end{bmatrix}$ (Emerald `#4CCB91`)<br>• Draw from origin with distinct colors.<br>• Display objective question card on right:<br>&nbsp;&nbsp;*"Are these vectors Linearly Independent or Dependent?"*<br>• Pulse highlight each vector as named. | `FadeIn(title)` (1.2s)<br>`Create(plane)` (1.5s)<br>`GrowArrow(v1, v2, v3)` + labels (2.5s)<br>`FadeIn(question_card)` (1.5s)<br>`Indicate(v1, v2, v3)` (2.5s)<br>`wait(13.0s)` |
| **00:22.2 – 00:41.5** | 19.3s | • Transition from coordinate plane to clean algebraic workspace.<br>• Section banner: **STEP 1: THE HOMOGENEOUS EQUATION**.<br>• Display central vector equation:<br>&nbsp;&nbsp;$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + c_3\mathbf{v}_3 = \mathbf{0}$<br>• Color-code scalar coefficients $c_1, c_2, c_3$ (Amber) and vectors $\mathbf{v}_i$ (matching vector colors).<br>• Zero vector $\mathbf{0}$ clearly distinguished with halo.<br>• Scalar legend card: $c_1, c_2, c_3 \in \mathbb{R}$ (Unknown scalars). | `FadeOut(plane_group)` (1.2s)<br>`Write(homogeneous_eq)` (2.0s)<br>`Create(zero_halo)` (1.0s)<br>`FadeIn(scalar_card)` (1.5s)<br>`wait(13.6s)` |
| **00:41.5 – 00:62.5** | 21.0s | • Section banner: **STEP 2: SUBSTITUTION & SIMPLIFICATION**.<br>• Substitute vectors into equation:<br>&nbsp;&nbsp;$c_1\begin{bmatrix}1\\0\end{bmatrix} + c_2\begin{bmatrix}0\\1\end{bmatrix} + c_3\begin{bmatrix}1\\1\end{bmatrix} = \begin{bmatrix}0\\0\end{bmatrix}$<br>• Show scalar multiplication:<br>&nbsp;&nbsp;$\begin{bmatrix}c_1\\0\end{bmatrix} + \begin{bmatrix}0\\c_2\end{bmatrix} + \begin{bmatrix}c_3\\c_3\end{bmatrix} = \begin{bmatrix}0\\0\end{bmatrix}$<br>• Animate component-wise addition to single vector equation:<br>&nbsp;&nbsp;$\begin{bmatrix} c_1 + c_3 \\ c_2 + c_3 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$ | `Write(substituted_eq)` (2.5s)<br>`Transform(substituted_eq, scaled_eq)` (2.0s)<br>`Transform(scaled_eq, single_vector_eq)` (2.0s)<br>`wait(14.5s)` |
| **00:62.5 – 00:76.8** | 14.3s | • Section banner: **STEP 3: SYSTEM OF LINEAR EQUATIONS**.<br>• Split vector equation into two scalar equations:<br>&nbsp;&nbsp;Top component: $c_1 + c_3 = 0$ (Eq 1)<br>&nbsp;&nbsp;Bottom component: $c_2 + c_3 = 0$ (Eq 2)<br>• Highlight equations with bounding cards.<br>• Prominent annotation card:<br>&nbsp;&nbsp;*"2 Equations, 3 Unknowns"* $\implies$ *"Free Variable Exists!"* | `Create(eq1_box, eq2_box)` (1.8s)<br>`Write(system_equations)` (2.0s)<br>`FadeIn(free_var_card)` (1.5s)<br>`Indicate(free_var_badge)` (1.2s)<br>`wait(7.8s)` |
| **00:76.8 – 00:87.5** | 10.7s | • Section banner: **STEP 4: FINDING A NONTRIVIAL SOLUTION**.<br>• Assign free variable: Set $c_3 = 1$ (highlighted in gold).<br>• Step 1: $c_1 + 1 = 0 \implies c_1 = -1$.<br>• Step 2: $c_2 + 1 = 0 \implies c_2 = -1$.<br>• Highlight results in emerald cards one by one. | `Write(c3_choice)` (1.5s)<br>`Write(c1_derivation)` (2.0s)<br>`Write(c2_derivation)` (2.0s)<br>`wait(5.2s)` |
| **00:87.5 – 00:98.5** | 11.0s | • Section banner: **STEP 5: VERIFICATION OF SOLUTION**.<br>• Prominent coefficient vector solution:<br>&nbsp;&nbsp;$(c_1, c_2, c_3) = (-1, -1, 1) \neq (0, 0, 0)$<br>• Substitute back into original vector equation:<br>&nbsp;&nbsp;$-\mathbf{v}_1 - \mathbf{v}_2 + \mathbf{v}_3 = \mathbf{0}$<br>• Or equivalently: $\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2$.<br>• Callout badge: *"Coefficients are NOT all zero $\implies$ Nontrivial Solution!"* | `FadeIn(solution_card)` (1.8s)<br>`Write(verification_math)` (2.0s)<br>`Indicate(nontrivial_badge)` (1.4s)<br>`wait(5.8s)` |
| **00:98.5 – 01:51.68** | 13.2s | • Clear derivation workspace.<br>• Final Verdict Card:<br>&nbsp;&nbsp;**LINEARLY DEPENDENT** (Emerald `#4CCB91`)<br>&nbsp;&nbsp;*"A nontrivial solution exists: (-1, -1, 1)"*<br>&nbsp;&nbsp;*"v3 is completely redundant: v3 = v1 + v2"*<br>• Transition banner to Scene 5:<br>&nbsp;&nbsp;*"Next: Geometric Meaning & 3D Vector Spaces"*<br>• Hold on clean transition-ready frame until 111.68s. | `FadeIn(verdict_card)` (1.8s)<br>`Create(verdict_border)` (1.0s)<br>`FadeIn(scene5_transition, shift=UP*0.2)` (1.2s)<br>`wait(9.2s)` (completes 111.68s exactly) |
