import streamlit as st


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
