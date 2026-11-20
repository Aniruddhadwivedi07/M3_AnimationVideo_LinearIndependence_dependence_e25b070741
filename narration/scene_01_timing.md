# Timeline & Synchronization Sheet — Scene 1: Hook / Context

**Scene:** `scenes/scene_01_intro.py` (`Scene01Intro`)  
**Audio File:** `audio/scene_01.mp3` (`code/media/audio/Scene_01.mp3`)  
**Actual Audio Duration:** 24.32 seconds  
**Master Timeline Target:** 24.32 seconds (matches audio duration exactly)  

---

## Sentence-Level Audio Alignment & Silence Detection

Measured silence boundaries from `silencedetect`:
- **0.00 – 1.93s**: *"Imagine having two vectors"*
- **1.93 – 2.45s**: [Pause: 0.52s]
- **2.45 – 4.12s**: *"and then introducing a third."*
- **4.12 – 4.63s**: [Pause: 0.51s]
- **4.63 – 8.94s**: *"But what if this third vector can already be created by combining the first two?"*
- **8.94 – 9.49s**: [Pause: 0.55s]
- **9.49 – 11.46s**: *"Does it actually contribute anything new?"*
- **11.46 – 11.96s**: [Pause: 0.50s]
- **11.96 – 15.61s**: *"This question leads us to a fundamental concept in linear algebra:"*
- **15.61 – 16.11s**: [Pause: 0.51s]
- **16.11 – 18.91s**: *"linear independence and linear dependence."*
- **18.91 – 19.41s**: [Pause: 0.50s]
- **19.41 – 24.32s**: *"Let's understand it through geometry, algebra, and a complete mathematical example."*

---

## Animation Keyframe Synchronization

| Timestamp Range | Segment Duration | Narration Phrase | Visual Action | Manim Animation / Technique | Intentional Pause / Transition |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **00:00 – 00:04.6** | 4.6s | *"Imagine having two vectors and then introducing a third."* | • Dark background (`#0C1017`).<br>• Fade in 2D coordinate plane.<br>• Draw vector $\mathbf{v}_1 = (2, 0)$ in cyan (`#45C9E8`) from origin.<br>• Draw vector $\mathbf{v}_2 = (0, 2)$ in yellow (`#F4B942`) from origin.<br>• Label both vectors clearly. | `Create(plane)` (1.1s)<br>`GrowArrow(v1)` + `Write(v1_label)` (0.9s)<br>`GrowArrow(v2)` + `Write(v2_label)` (0.9s)<br>`wait(1.7s)` | Both vectors remain visible; aligned with the silence boundary at $4.62\text{s}$. |
| **00:04.6 – 00:09.5** | 4.9s | *"But what if this third vector can already be created by combining the first two?"* | • Draw vector $\mathbf{v}_3 = (2, 2)$ from origin in accent coral (`#F07878`).<br>• Highlight endpoint $(2, 2)$ with pulse circle.<br>• Display label $\mathbf{v}_3 = \begin{bmatrix}2\\2\end{bmatrix}$ and set badge $S = \{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$. | `GrowArrow(v3)` + `Write(v3_label)` (1.0s)<br>`FadeIn(badge)` + `FadeIn(set_tex)` (0.8s)<br>`endpoint_glow` pulse (1.0s)<br>`wait(2.1s)` | Aligns with the natural sentence boundary at $9.49\text{s}$. |
| **00:09.5 – 00:14.5** | 5.0s | *"Does it actually contribute anything new?"* | • Demonstrate head-to-tail vector addition.<br>• Copy $\mathbf{v}_2$ and translate it to the head of $\mathbf{v}_1$.<br>• Dashed projection lines connect axes to $(2, 2)$.<br>• Display vector addition equation $\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2$.<br>• Show highlight note: *"Already reachable by combination"*. | `Create(proj_h, proj_v)` (0.7s)<br>`TransformFromCopy(v2, v2_tail)` (1.2s)<br>`Write(eq_addition)` (1.2s)<br>`FadeIn(redundant_callout)` (0.6s)<br>`wait(1.3s)` | Mathematically connects head-to-tail addition to linear combination. |
| **00:14.5 – 00:24.3** | 9.8s | *"This question leads us to a fundamental concept in linear algebra: linear independence and linear dependence. Let's understand it through geometry, algebra, and a complete mathematical example."* | • Hold completed vector construction momentarily ($0.8\text{s}$).<br>• Smoothly fade out geometry ($1.0\text{s}$).<br>• Academic title card:<br>&nbsp;&nbsp;&nbsp;&nbsp;**LINEAR INDEPENDENCE**<br>&nbsp;&nbsp;&nbsp;&nbsp;**AND DEPENDENCE**<br>• Subtitle: *"Geometry • Algebra • Complete Examples"*. | `wait(0.8s)`<br>`FadeOut(construction_group)` (1.0s)<br>`Write(title_lines)` (1.5s)<br>`FadeIn(subtitle)` (0.9s)<br>`wait(5.6s)` | Holds on clean transition-ready frame until narration ends cleanly at $24.32\text{s}$. |

---

## Audio Synchronization Verification
- **Audio file**: `code/media/audio/Scene_01.mp3` (mirrored to `audio/scene_01.mp3` and `code/audio/scene_01.mp3`).
- **Duration**: Exactly $24.32\text{s}$ ($730$ frames at $30\text{fps}$, $1459$ frames at $60\text{fps}$).
- **Video-Audio Muxing**: `render_preview.sh` and `render_final.sh` automatically detect `audio/scene_01.mp3` and mux with `-c:a aac -shortest -movflags +faststart`.
