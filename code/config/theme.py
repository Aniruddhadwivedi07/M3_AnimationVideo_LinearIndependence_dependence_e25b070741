"""
Common theme and styling configuration for the Linear Algebra Manim project.
Visual Identity: Dark academic / modern scientific aesthetic.
"""

from manim import *

# Background and Canvas Colors
BG_COLOR = "#0C1017"
GRID_COLOR = "#1B2230"
AXIS_COLOR = "#2D3748"
TEXT_COLOR = "#F7FAFC"
SUBTEXT_COLOR = "#A0AEC0"

# Specific Palette from Master Specification:
# - Primary vector colour: #45C9E8 (Cyan)
# - Secondary vector colour: #F4B942 (Warm Amber / Gold)
# - Highlight colour: #4CCB91 (Emerald Green)
# - Accent colour: #F07878 (Coral / Rose Red)
COLOR_V1 = "#45C9E8"         # Primary vector
COLOR_V2 = "#F4B942"         # Secondary vector
COLOR_V3 = "#F07878"         # Accent / Dependent vector
COLOR_HIGHLIGHT = "#4CCB91"  # Highlight / Success / Linear combinations
COLOR_MUTED = "#4A5568"      # Grid accents / Dashed projection lines

# Common font sizes
FONT_TITLE = 42
FONT_SUBTITLE = 26
FONT_MATH = 32
FONT_LABEL = 24
FONT_CAPTION = 20

def get_base_plane(x_range=[-1.0, 4.5, 1], y_range=[-1.0, 3.5, 1]):
    """Creates a standardized dark-themed 2D coordinate plane."""
    plane = NumberPlane(
        x_range=x_range,
        y_range=y_range,
        background_line_style={
            "stroke_color": GRID_COLOR,
            "stroke_width": 1.2,
            "stroke_opacity": 0.65,
        },
        axis_config={
            "stroke_color": AXIS_COLOR,
            "stroke_width": 2,
            "include_numbers": False,
        },
    )
    return plane

def create_vector_arrow(plane, coords, color, stroke_width=5):
    """Creates a consistent vector arrow originating from (0,0)."""
    return Arrow(
        start=plane.c2p(0, 0),
        end=plane.c2p(coords[0], coords[1]),
        buff=0,
        color=color,
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=0.18,
    )
