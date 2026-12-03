import streamlit as st

from pathlib import Path
from math import sin, factorial
from html import escape
from xml.etree import ElementTree as ET

from styles import apply_expander_style, difficulty_svg


st.set_page_config(
    page_title="Math Lab",
    page_icon="📐",
    layout="wide"
)


# ==========================================
# ASSETS
# ==========================================

ASSETS_DIR = Path(__file__).resolve().parent / "assets"


# ==========================================
# CUSTOM STYLING
# ==========================================

# ==========================================
# CHAPTER TITLE STYLING
# ==========================================

st.html("""
<style>

div[class*="st-key-chapter_card_"]
[data-testid="stPageLink"] p {
    font-size: 24px !important;
    font-weight: 600 !important;
    color: #FFFFFF !important;
}

</style>
""")

st.html("""
<style>

/* Hero section */

.mathlab-hero {
    background: linear-gradient(
        125deg,
        #391521 25%,
        #68283F 50%,
        #1B1218 95%
    );
    border: 1px solid #55406E;
    border-radius: 18px;
    padding: 38px 42px;
    margin-bottom: 30px;
}

.mathlab-brand {
    font-size: 14px;
    font-weight: 600;
    letter-spacing: 3px;
    color: #BEA5E8;
    margin-bottom: 12px;
}

.mathlab-title {
    font-size: 56px;
    font-weight: 750;
    letter-spacing: -1.5px;
    color: #FFFFFF;
    margin-bottom: 12px;
}

.mathlab-motto {
    font-size: 23px;
    font-weight: 500;
    color: #DDC8FF;
    margin-bottom: 16px;
}

.mathlab-description {
    font-size: 16px;
    line-height: 1.7;
    color: #C8C0D3;
    max-width: 760px;
}


/* Module descriptions */

.module-description {
    color: #B5AABD;
    font-size: 15px;
    line-height: 1.7;
    margin-bottom: 14px;
}


/* Explore module links */

div[class*="st-key-module_card_"]
[data-testid="stPageLink"] a {
    color: #FFB347 !important;
    background-color: transparent !important;
    padding-left: 0;
    font-weight: 600;
}

div[class*="st-key-module_card_"]
[data-testid="stPageLink"] a * {
    color: #FFB347 !important;
}

div[class*="st-key-module_card_"]
[data-testid="stPageLink"] a:hover {
    background-color: #391521 !important;
    border-radius: 6px;
}


/* Module overview header */

.module-overview {
    background: linear-gradient(
        125deg,
        #391521 25%,
        #68283F 50%,
        #1B1218 95%
        );
    border: 1px solid #55406E;
    border-radius: 16px;
    padding: 30px 34px;
    margin-bottom: 24px;
}

.module-overview-label {
    color: #FFB347;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.module-overview-title {
    color: #FFFFFF;
    font-size: 40px;
    font-weight: 700;
    margin-bottom: 12px;
}

.module-overview-description {
    color: #C8C0D3;
    font-size: 16px;
    line-height: 1.7;
    max-width: 850px;
}


/* Learning path */

.mathlab-learning-path {
    background: #391521;
    border-left: 3px solid #913452;
    border-radius: 8px;
    padding: 20px 24px;
    color: #F1E0E6;
    line-height: 2;
}


/* Mobile */

@media (max-width: 700px) {

    .mathlab-hero {
        padding: 26px 22px;
    }

    .mathlab-title {
        font-size: 39px;
    }

    .mathlab-motto {
        font-size: 18px;
    }

    .mathlab-description {
        font-size: 14px;
    }

    .module-overview {
        padding: 22px;
    }

    .module-overview-title {
        font-size: 28px;
    }
}

</style>
""")


# ==========================================
# TAYLOR POLYNOMIALS — SVG ILLUSTRATION
# ==========================================

def generate_taylor_svg():

    width = 400
    height = 240

    center_x = 200
    center_y = 120

    scale_x = 32
    scale_y = 38

    background = "#22151D"
    grid_color = "#48313F"

    sine_color = "#F4FF00"
    polynomial_color = "#FF303F"

    parts = [

        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="400" height="240" '
        'viewBox="0 0 400 240">',

        '<defs>'
        '<clipPath id="taylor_clip">'
        '<rect width="400" height="240"/>'
        '</clipPath>'
        '</defs>',

        f'<rect width="{width}" height="{height}" '
        f'fill="{background}"/>'

    ]


    # ======================================
    # COORDINATE GRID
    # ======================================

    for x in range(0, width + 1, 40):

        parts.append(
            f'<line x1="{x}" y1="0" '
            f'x2="{x}" y2="{height}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.65"/>'
        )

    for y in range(0, height + 1, 20):

        parts.append(
            f'<line x1="0" y1="{y}" '
            f'x2="{width}" y2="{y}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.65"/>'
        )


    # ======================================
    # SVG PATH GENERATION
    # ======================================

    def create_path(function):

        coordinates = []

        for i in range(1001):

            px = i * width / 1000

            x = (px - center_x) / scale_x

            py = center_y - scale_y * function(x)

            command = "M" if i == 0 else "L"

            coordinates.append(
                f"{command}{px:.3f},{py:.3f}"
            )

        return " ".join(coordinates)


    # ======================================
    # TAYLOR POLYNOMIAL
    # ======================================

    def taylor_polynomial(x, degree):

        return sum(
            (-1)**k
            * x**(2*k + 1)
            / factorial(2*k + 1)

            for k in range((degree + 1) // 2)
        )


    # ======================================
    # ORIGINAL SINE FUNCTION
    # ======================================

    parts.append(
        '<g clip-path="url(#taylor_clip)">'
    )

    sine_path = create_path(sin)

    parts.append(
        f'<path d="{sine_path}" '
        'fill="none" '
        f'stroke="{sine_color}" '
        'stroke-width="4.5"/>'
    )


    # ======================================
    # TAYLOR APPROXIMATIONS
    # ======================================

    for degree in [1, 3, 5, 7, 9, 11]:

        polynomial_path = create_path(
            lambda x: taylor_polynomial(x, degree)
        )

        parts.append(
            f'<path d="{polynomial_path}" '
            'fill="none" '
            f'stroke="{polynomial_color}" '
            'stroke-width="1.7"/>'
        )

    parts.append("</g>")
    parts.append("</svg>")

    return "".join(parts)

# ==========================================
# GRADIENT DESCENT — SVG ILLUSTRATION
# ==========================================

def generate_gradient_svg():

    width = 400
    height = 240

    center_x = 200
    center_y = 120

    background = "#22151D"
    grid_color = "#48313F"
    path_color = "#FF303F"

    rotation = -18

    parts = [

        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="400" height="240" '
        'viewBox="0 0 400 240">',

        f'<rect width="{width}" height="{height}" '
        f'fill="{background}"/>'

    ]


    # ======================================
    # COORDINATE GRID
    # ======================================

    for x in range(0, width + 1, 40):

        parts.append(
            f'<line x1="{x}" y1="0" '
            f'x2="{x}" y2="{height}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.65"/>'
        )

    for y in range(0, height + 1, 20):

        parts.append(
            f'<line x1="0" y1="{y}" '
            f'x2="{width}" y2="{y}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.65"/>'
        )


    # ======================================
    # ROTATED COORDINATE SYSTEM
    # ======================================

    parts.append(
        f'<g transform="translate({center_x} {center_y}) '
        f'rotate({rotation})">'
    )


    # ======================================
    # ELLIPTICAL CONTOUR LINES
    # ======================================

    contours = [

        (30,  "#54278F"),
        (58,  "#414487"),
        (86,  "#2A788E"),
        (114, "#22A884"),
        (142, "#7AD151"),
        (170, "#FDE725")

    ]

    for radius, color in contours:

        rx = radius
        ry = radius / (6**0.5)

        parts.append(
            f'<ellipse cx="0" cy="0" '
            f'rx="{rx}" ry="{ry:.3f}" '
            'fill="none" '
            f'stroke="{color}" '
            'stroke-width="1.5"/>'
        )


    # ======================================
    # GRADIENT DESCENT ITERATIONS
    # ======================================

    alpha = 0.24

    u = -150
    v = -105

    iterations = 10

    points = [(u, v)]

    for _ in range(iterations):

        grad_u = u
        grad_v = 6 * v

        u = u - alpha * grad_u
        v = v - alpha * grad_v

        points.append((u, v))


    # ======================================
    # GRADIENT DESCENT PATH
    # ======================================

    path = " ".join(
        f"{u:.3f},{v:.3f}"
        for u, v in points
    )

    parts.append(
        f'<polyline points="{path}" '
        'fill="none" '
        f'stroke="{path_color}" '
        'stroke-width="2.3" '
        'stroke-linejoin="round" '
        'stroke-linecap="round"/>'
    )


    # ======================================
    # ITERATION MARKERS
    # ======================================

    for u, v in points:

        parts.append(
            f'<circle cx="{u:.3f}" '
            f'cy="{v:.3f}" '
            'r="2.8" '
            f'fill="{path_color}"/>'
        )


    parts.append("</g>")
    parts.append("</svg>")

    return "".join(parts)

# ==========================================
# DERIVATIVES — SVG ILLUSTRATION
# ==========================================

def generate_derivatives_svg():

    width = 400
    height = 240

    background = "#22151D"
    grid_color = "#48313F"

    function_color = "#67D5CF"
    tangent_color = "#FF303F"
    zoom_color = "#FFB347"


    # ======================================
    # FUNCTION AND TANGENT
    # ======================================

    def function(x):

        return 203 - 0.005 * (x - 60)**2


    # Point of tangency

    x0 = 160
    y0 = function(x0)

    slope = -0.01 * (x0 - 60)


    def tangent(x):

        return y0 + slope * (x - x0)


    # ======================================
    # ZOOM PARAMETERS
    # ======================================

    selection_size = 44

    half_selection = selection_size / 2

    selection_x = x0 - half_selection
    selection_y = y0 - half_selection

    inset_x = 264
    inset_y = 106
    inset_size = 124

    zoom_scale = inset_size / selection_size

    inset_center_x = inset_x + inset_size / 2
    inset_center_y = inset_y + inset_size / 2


    # ======================================
    # SVG INITIALIZATION
    # ======================================

    parts = [

        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="400" height="240" '
        'viewBox="0 0 400 240">',

        '<defs>',

        '<clipPath id="derivative_main_clip">'
        '<rect width="400" height="240"/>'
        '</clipPath>',

        '<clipPath id="derivative_zoom_clip">'
        f'<rect x="{inset_x}" y="{inset_y}" '
        f'width="{inset_size}" height="{inset_size}" '
        'rx="3"/>'
        '</clipPath>',

        '</defs>',

        f'<rect width="{width}" height="{height}" '
        f'fill="{background}"/>'

    ]


    # ======================================
    # MAIN COORDINATE GRID
    # ======================================

    for x in range(0, width + 1, 40):

        parts.append(
            f'<line x1="{x}" y1="0" '
            f'x2="{x}" y2="{height}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.65"/>'
        )

    for y in range(0, height + 1, 20):

        parts.append(
            f'<line x1="0" y1="{y}" '
            f'x2="{width}" y2="{y}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.65"/>'
        )


    parts.append(
        '<g clip-path="url(#derivative_main_clip)">'
    )


    # ======================================
    # ZOOM CONNECTING LINES
    # ======================================

    selection_right = selection_x + selection_size
    selection_bottom = selection_y + selection_size

    parts.append(
        f'<polygon points="'
        f'{selection_right},{selection_y} '
        f'{inset_x},{inset_y} '
        f'{inset_x},{inset_y + inset_size} '
        f'{selection_right},{selection_bottom}" '
        f'fill="{zoom_color}" '
        'opacity="0.035"/>'
    )

    parts.append(
        f'<line x1="{selection_right}" '
        f'y1="{selection_y}" '
        f'x2="{inset_x}" y2="{inset_y}" '
        f'stroke="{zoom_color}" '
        'stroke-width="0.9" opacity="0.55"/>'
    )

    parts.append(
        f'<line x1="{selection_right}" '
        f'y1="{selection_bottom}" '
        f'x2="{inset_x}" '
        f'y2="{inset_y + inset_size}" '
        f'stroke="{zoom_color}" '
        'stroke-width="0.9" opacity="0.55"/>'
    )


    # ======================================
    # ORIGINAL FUNCTION
    # ======================================

    function_points = []

    for i in range(801):

        x = i * width / 800
        y = function(x)

        command = "M" if i == 0 else "L"

        function_points.append(
            f"{command}{x:.3f},{y:.3f}"
        )

    function_path = " ".join(function_points)

    parts.append(
        f'<path d="{function_path}" '
        'fill="none" '
        f'stroke="{function_color}" '
        'stroke-width="3" '
        'stroke-linecap="round"/>'
    )


    # ======================================
    # TANGENT LINE
    # ======================================

    parts.append(
        f'<line x1="0" y1="{tangent(0)}" '
        f'x2="{width}" y2="{tangent(width)}" '
        f'stroke="{tangent_color}" '
        'stroke-width="2.3" '
        'stroke-linecap="round"/>'
    )


    # ======================================
    # SELECTION RECTANGLE
    # ======================================

    parts.append(
        f'<rect x="{selection_x}" '
        f'y="{selection_y}" '
        f'width="{selection_size}" '
        f'height="{selection_size}" '
        'fill="none" '
        f'stroke="{zoom_color}" '
        'stroke-width="1.2" '
        'opacity="0.85"/>'
    )


    # ======================================
    # POINT OF TANGENCY
    # ======================================

    parts.append(
        f'<circle cx="{x0}" cy="{y0}" '
        'r="3.7" '
        f'fill="{tangent_color}"/>'
    )

    parts.append("</g>")


    # ======================================
    # ZOOMED REGION — BACKGROUND
    # ======================================

    parts.append(
        f'<rect x="{inset_x}" y="{inset_y}" '
        f'width="{inset_size}" height="{inset_size}" '
        'rx="3" '
        f'fill="{background}"/>'
    )

    parts.append(
        '<g clip-path="url(#derivative_zoom_clip)">'
    )


    # ======================================
    # ZOOM COORDINATE TRANSFORMATION
    # ======================================

    def zoom_x(x):

        return inset_center_x + zoom_scale * (x - x0)


    def zoom_y(y):

        return inset_center_y + zoom_scale * (y - y0)


    # ======================================
    # ZOOMED COORDINATE GRID
    # ======================================

    for x in range(140, 181, 10):

        px = zoom_x(x)

        parts.append(
            f'<line x1="{px:.3f}" y1="{inset_y}" '
            f'x2="{px:.3f}" '
            f'y2="{inset_y + inset_size}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.6"/>'
        )

    for y in range(140, 171, 10):

        py = zoom_y(y)

        parts.append(
            f'<line x1="{inset_x}" y1="{py:.3f}" '
            f'x2="{inset_x + inset_size}" '
            f'y2="{py:.3f}" '
            f'stroke="{grid_color}" '
            'stroke-width="0.6"/>'
        )


    # ======================================
    # ZOOMED ORIGINAL FUNCTION
    # ======================================

    zoomed_points = []

    for i in range(301):

        x = selection_x + i * selection_size / 300

        px = zoom_x(x)
        py = zoom_y(function(x))

        command = "M" if i == 0 else "L"

        zoomed_points.append(
            f"{command}{px:.3f},{py:.3f}"
        )

    zoomed_path = " ".join(zoomed_points)

    parts.append(
        f'<path d="{zoomed_path}" '
        'fill="none" '
        f'stroke="{function_color}" '
        'stroke-width="3.1"/>'
    )


    # ======================================
    # ZOOMED TANGENT LINE
    # ======================================

    x_left = selection_x
    x_right = selection_x + selection_size

    parts.append(
        f'<line x1="{zoom_x(x_left):.3f}" '
        f'y1="{zoom_y(tangent(x_left)):.3f}" '
        f'x2="{zoom_x(x_right):.3f}" '
        f'y2="{zoom_y(tangent(x_right)):.3f}" '
        f'stroke="{tangent_color}" '
        'stroke-width="2"/>'
    )


    # ======================================
    # ZOOMED POINT OF TANGENCY
    # ======================================

    parts.append(
        f'<circle cx="{inset_center_x}" '
        f'cy="{inset_center_y}" '
        'r="3.5" '
        f'fill="{tangent_color}"/>'
    )

    parts.append("</g>")


    # ======================================
    # ZOOMED REGION — BORDER
    # ======================================

    parts.append(
        f'<rect x="{inset_x}" y="{inset_y}" '
        f'width="{inset_size}" height="{inset_size}" '
        'rx="3" '
        'fill="none" '
        f'stroke="{zoom_color}" '
        'stroke-width="1.3"/>'
    )


    parts.append("</svg>")

    return "".join(parts)

# ==========================================
# MODULE DEFINITIONS
# ==========================================

MODULES = {

    # --------------------------------------
    # FOUNDATIONS OF ANALYSIS
    # --------------------------------------

    "foundations": {

        "title": "Foundations of Analysis",
        "icon": "📘",
        "image": "foundations.svg",

        "description": (
            "Explore the foundations of real analysis, "
            "including the real number system, sequences, "
            "convergence, limits, and continuity."
        ),

        "chapters": [

            (
                "real_numbers.py",
                "The Real Number System",
                "📖",
                "Explore the fundamental properties of "
                "real numbers, bounds, and completeness."
            ),

            (
                "sequences.py",
                "Sequences and Convergence",
                "📈",
                "Understand convergence, limits, boundedness, "
                "and monotone sequences."
            )

        ]
    },


    # --------------------------------------
    # DERIVATIVES
    # --------------------------------------

    "derivatives": {

        "title": "Derivatives",
        "icon": "📚",
        "image": "derivatives.svg",

        "description": (
            "Build a rigorous understanding of derivatives, "
            "differentiability, and the rules of differentiation."
        ),

        "chapters": [

            (
                "derivative.py",
                "Understanding Derivatives",
                "📐",
                "Explore the geometric meaning and "
                "mathematical definition of the derivative."
            ),

            (
                "differentiability.py",
                "Differentiability & Rules",
                "📖",
                "Study differentiability and the fundamental "
                "rules of differentiation."
            ),

            (
                "a_deeper_look_at_differentiability.py",
                "A Deeper Look at Differentiability",
                "🔬",
                "Understand differentiability through "
                "linear approximation."
            )

        ]
    },


    # --------------------------------------
    # TAYLOR POLYNOMIALS
    # --------------------------------------

    "taylor": {

        "title": "Taylor Polynomials",
        "icon": "📈",
        "image": "taylor.svg",

        "description": (
            "Understand polynomial approximations, "
            "Taylor's theorem, and the behavior "
            "of approximation errors."
        ),

        "chapters": [

            (
                "Taylor.py",
                "Interactive Visualization",
                "📈",
                "Explore Taylor polynomial approximations "
                "interactively."
            ),

            (
                "taylor_theory.py",
                "Theory & Proof",
                "📖",
                "Understand the mathematical foundations "
                "of Taylor's theorem."
            ),

            (
                "taylor_error.py",
                "Error Analysis",
                "📊",
                "Investigate the accuracy of polynomial "
                "approximations."
            )

        ]
    },


    # --------------------------------------
    # MULTIVARIABLE DIFFERENTIATION
    # --------------------------------------

    "multivariable": {

        "title": "Multivariable Differentiation",
        "icon": "🧭",
        "image": "multivariable.svg",

        "description": (
            "Extend differentiation to several variables "
            "and explore gradients, directional derivatives, "
            "and the multivariable chain rule."
        ),

        "chapters": [

            (
                "partial_derivatives.py",
                "Partial Derivatives",
                "📐",
                "Study rates of change with respect "
                "to individual variables."
            ),

            (
                "multivariable_differentiability.py",
                "Differentiability in Several Variables",
                "📖",
                "Explore linear approximations and "
                "the total derivative."
            ),

            (
                "directional_derivatives.py",
                "Gradient & Directional Derivatives",
                "🧭",
                "Understand directional change and "
                "the geometry of the gradient."
            ),

            (
                "multivariable_chain_rule.py",
                "The Multivariable Chain Rule",
                "🔗",
                "Study the differentiation of "
                "composite multivariable functions."
            )

        ]
    },


    # --------------------------------------
    # GRADIENT DESCENT
    # --------------------------------------

    "gradient": {

        "title": "Gradient Descent",
        "icon": "📉",
        "image": "gradient.svg",

        "description": (
            "Explore iterative optimization algorithms, "
            "convergence principles, and the mathematical "
            "theory behind gradient descent."
        ),

        "chapters": [

            (
                "gradient.py",
                "Interactive Visualization",
                "📉",
                "Visualize the iterative process of "
                "gradient descent."
            ),

            (
                "gradient_theory.py",
                "Theory & Proof",
                "📖",
                "Study the mathematical principles "
                "underlying gradient descent."
            )

        ]
    }

}


# ==========================================
# MODULE IMAGE
# ==========================================

def show_module_image(module):

    image_path = ASSETS_DIR / module["image"]

    # Use an external SVG file if it exists.

    if image_path.is_file():

        try:

            svg = image_path.read_text(
                encoding="utf-8-sig"
            ).strip()

            # Validate the SVG.

            root = ET.fromstring(svg)

            if root.tag.split("}")[-1] != "svg":
                raise ValueError("Invalid SVG file.")

            # Remove any XML declaration before the SVG.

            start = svg.find("<svg")

            if start == -1:
                raise ValueError("SVG element not found.")

            svg = svg[start:]

        except (
            OSError,
            UnicodeError,
            ET.ParseError,
            ValueError
        ):

            svg = None

        if svg is not None:

            st.image(
                svg,
                use_container_width=True
            )

            return


    # Built-in Taylor illustration.
    # No external image file is required.

    # ======================================
    # BUILT-IN MODULE ILLUSTRATIONS
    # ======================================

    if module["image"] == "taylor.svg":

        st.image(
            generate_taylor_svg(),
            use_container_width=True
        )

    elif module["image"] == "gradient.svg":

        st.image(
            generate_gradient_svg(),
            use_container_width=True
        )

    elif module["image"] == "derivatives.svg":

        st.image(
            generate_derivatives_svg(),
            use_container_width=True
        )
    
    elif module["image"] == "multivariable.svg":

        st.image(
            str(Path(__file__).resolve().parent / "multivariable.png"),
            use_container_width=True
        )

    elif module["image"] == "foundations.svg":

        st.image(
            str(Path(__file__).resolve().parent / "foundations.png"),
            use_container_width=True
        )

# ==========================================
# MODULE CARD
# ==========================================

def module_card(module_key):

    module = MODULES[module_key]

    with st.container(
        border=True,
        key=f"module_card_{module_key}"
    ):

        # Module illustration

        show_module_image(module)

        # Module title

        st.subheader(
            module["title"]
        )

        # Module description

        st.html(
            '<div class="module-description">'
            f'{escape(module["description"])}'
            '</div>'
        )

        # Navigation to module overview

        st.page_link(
            module["overview_page"],
            label="Explore module →"
        )


# ==========================================
# MODULE OVERVIEW PAGE
# ==========================================

def module_overview(module_key):

    module = MODULES[module_key]

    # ======================================
    # BACK TO HOME
    # ======================================

    st.page_link(
        HOME_PAGE,
        label="← Back to Home"
    )


    # ======================================
    # MODULE HEADER
    # ======================================

    overview_html = (

        '<div class="module-overview">'

        '<div class="module-overview-label">'
        'MODULE OVERVIEW'
        '</div>'

        '<div class="module-overview-title">'
        f'{escape(module["title"])}'
        '</div>'

        '<div class="module-overview-description">'
        f'{escape(module["description"])}'
        '</div>'

        '</div>'
    )

    st.html(overview_html)


    # ======================================
    # CHAPTERS
    # ======================================

    st.header("Chapters")

    st.markdown(
        "Choose a chapter to explore its concepts, "
        "visualizations, and mathematical theory."
    )

    st.write("")

    for i, chapter in enumerate(
        module["chapters"],
        start=1
    ):

        filename, title, icon, description = chapter

        with st.container(
            border=True,
            key=f"chapter_card_{module_key}_{i}"
        ):

            st.page_link(
                filename,
                label=f"{i:02d} — {title}",
                icon=icon
            )

            st.caption(description)


    # ======================================
    # FOOTER
    # ======================================

    st.divider()

    st.caption(
        "Math Lab — Explore. Understand. Prove."
    )


# ==========================================
# MODULE PAGE FACTORY
# ==========================================

def create_module_overview(module_key):

    def overview():

        module_overview(module_key)

    return overview


# ==========================================
# HOME PAGE
# ==========================================

def home():

    apply_expander_style()


    # ======================================
    # HERO SECTION
    # ======================================

    hero_html = (

        '<div class="mathlab-hero">'

        '<div class="mathlab-brand">'
        'INTERACTIVE MATHEMATICS'
        '</div>'

        '<div class="mathlab-title">'
        'Σ Math Lab'
        '</div>'

        '<div class="mathlab-motto">'
        'Visualize the idea. Understand the proof.'
        '</div>'

        '<div class="mathlab-description">'
        'Explore university-level mathematics through '
        'interactive visualizations, rigorous mathematical '
        'theory, and carefully explained proofs.'
        '</div>'

        '</div>'
    )

    st.html(hero_html)


    # ======================================
    # ABOUT THE PROOF DIFFICULTY RATINGS
    # ======================================

    with st.expander(
        "About the Proof Difficulty Ratings",
        expanded=False
    ):

        st.markdown(

            '<div style="'
            'text-align:center;'
            'margin:10px 0 20px 0;'
            '">'

            f'<img src="data:image/svg+xml,'
            f'{difficulty_svg(3.5)}" '
            'width="140">'

            '</div>',

            unsafe_allow_html=True
        )

        st.markdown("""
        Proof difficulty ratings provide a subjective
        assessment of the conceptual and technical
        complexity of each proof, taking into account
        the estimated time and effort required to
        understand it.

        Difficulty is assessed relative to the current
        module rather than across the entire platform.

        *The ratings are intended as a guide,
        not as a measure of mathematical ability.*
        """)


    # ======================================
    # MODULES
    # ======================================

    st.header("Explore Mathematics")

    st.markdown(
        "Choose a topic to explore its concepts, "
        "visualizations, and mathematical foundations."
    )

    st.write("")


    # ======================================
    # FIRST ROW
    # ======================================

    left, right = st.columns(2, gap="large")

    with left:

        module_card("derivatives")

    with right:

        module_card("taylor")


    # ======================================
    # SECOND ROW
    # ======================================

    left2, right2 = st.columns(2, gap="large")

    with left2:

        module_card("multivariable")

    with right2:

        module_card("gradient")


    # ======================================
    # THIRD ROW
    # ======================================

    left3, right3 = st.columns(2, gap="large")

    with left3:

        module_card("foundations")


    # ======================================
    # SUGGESTED LEARNING PATHS
    # ======================================

    st.write("")

    st.divider()

    st.subheader("Suggested Learning Paths")

    learning_html = (

        '<div class="mathlab-learning-path">'

        '<strong>Foundations:</strong> '
        'Derivatives → Differentiability → Taylor Polynomials'

        '<br>'

        '<strong>Multivariable Analysis:</strong> '
        'Partial Derivatives → Differentiability → '
        'Directional Derivatives → Chain Rule'

        '<br>'

        '<strong>Optimization:</strong> '
        'Gradient & Directional Derivatives → Gradient Descent'

        '</div>'
    )

    st.html(learning_html)

    st.write("")

    st.caption(
        "Math Lab — Explore. Understand. Prove."
    )


# ==========================================
# REGISTER HOME PAGE
# ==========================================

HOME_PAGE = st.Page(
    home,
    title="Home",
    icon="🏠",
    default=True
)


# ==========================================
# REGISTER MODULE OVERVIEW PAGES
# ==========================================

for module_key, module in MODULES.items():

    module["overview_page"] = st.Page(

        create_module_overview(module_key),

        title="Overview",

        icon=module["icon"],

        url_path=f"{module_key}_overview"
    )


# ==========================================
# PAGE NAVIGATION
# ==========================================

pages = {

    "": [HOME_PAGE]

}


# Automatically register all modules
# and their chapters.

for module_key, module in MODULES.items():

    module_pages = [
        module["overview_page"]
    ]

    for chapter in module["chapters"]:

        filename, title, icon, description = chapter

        navigation_title = title

        if title == "Interactive Visualization":

            navigation_title = "Visualization"

        module_pages.append(

            st.Page(
                filename,
                title=navigation_title,
                icon=icon
            )
        )

    pages[module["title"]] = module_pages


# ==========================================
# RUN NAVIGATION
# ==========================================

pg = st.navigation(
    pages,
    position="top"
)


# ==========================================
# BACK TO MODULE NAVIGATION
# ==========================================

for module in MODULES.values():

    chapter_pages = pages[module["title"]][1:]

    if any(
        pg.url_path == chapter.url_path
        for chapter in chapter_pages
    ):

        st.page_link(
            module["overview_page"],
            label=f"Back to {module['title']}",
            icon=":material/arrow_back:"
        )

        break


pg.run()