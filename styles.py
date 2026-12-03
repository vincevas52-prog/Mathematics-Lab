import streamlit as st

from contextlib import contextmanager
from urllib.parse import quote
from hashlib import sha256


# ==========================================
# EXPANDER STYLE
# ==========================================

def apply_expander_style():
    st.markdown(
        """
        <style>
        /* Expander fejléc */
        div[data-testid="stExpander"] > details > summary {
            background-color: #391521;
            color: #FFFFFF;
            border-radius: 8px;
            padding: 12px 16px;
        }

        /* Hover */
        div[data-testid="stExpander"] > details > summary:hover {
            background-color: #652238;
        }

        /* Fejléc szövege */
        div[data-testid="stExpander"] > details > summary * {
            color: #FFFFFF;
        }

        /* Lenyitott bizonyítás háttere */
        div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
            background-color: #282126;
            padding: 20px;
            border-radius: 0 0 8px 8px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ==========================================
# PROOF DIFFICULTY — COLORS
# ==========================================

STAR_FILLED = "#FFB347"
STAR_EMPTY = "#71677D"


# ==========================================
# STAR GENERATION
# ==========================================

def difficulty_svg(difficulty):

    stars = ""

    for i in range(5):

        fill = max(0, min(1, difficulty - i))
        percentage = fill * 100

        stars += f"""
        <defs>
            <linearGradient id="star{i}">
                <stop offset="{percentage}%"
                      stop-color="{STAR_FILLED}"/>

                <stop offset="{percentage}%"
                      stop-color="{STAR_EMPTY}"/>
            </linearGradient>
        </defs>

        <path
            transform="translate({i * 22}, 0)"
            d="M11 1 L14 7.5 L21 8.5
               L16 13.5 L17.5 21 L11 17.5
               L4.5 21 L6 13.5 L1 8.5 L8 7.5 Z"
            fill="url(#star{i})"
        />
        """

    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg"
         width="110"
         height="22"
         viewBox="0 0 110 22">

        {stars}

    </svg>
    """

    return quote(svg, safe="")


# ==========================================
# PROOF DIFFICULTY CSS
# ==========================================

def apply_proof_style():

    css = ""

    for rating in range(2, 11):

        difficulty = rating / 2
        svg = difficulty_svg(difficulty)

        selector = (
            f'[class*="st-key-proof_rating_{rating}_"] '
            '[data-testid="stExpander"] > details > summary'
        )

        css += f"""

        {selector} {{
            display: flex !important;
            align-items: center !important;
            gap: 12px;
        }}

        {selector}::after {{
            content: "";
            display: block;

            width: 100px;
            height: 20px;

            flex-shrink: 0;
            margin-left: auto;

            background-image:
                url("data:image/svg+xml,{svg}");

            background-size: contain;
            background-repeat: no-repeat;
            background-position: center;

            pointer-events: none;
        }}

        """

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


# ==========================================
# CUSTOM PROOF EXPANDER
# ==========================================

@contextmanager
def proof_expander(title, difficulty, expanded=False):

    if not 1 <= difficulty <= 5:
        raise ValueError(
            "Difficulty must be between 1 and 5."
        )

    if difficulty * 2 != int(difficulty * 2):
        raise ValueError(
            "Difficulty must be in increments of 0.5."
        )

    rating = int(difficulty * 2)

    unique_id = sha256(
        title.encode("utf-8")
    ).hexdigest()[:12]

    key = f"proof_rating_{rating}_{unique_id}"

    with st.container(key=key):

        with st.expander(title, expanded=expanded):

            yield