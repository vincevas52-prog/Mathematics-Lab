import streamlit as st
import numpy as np
import plotly.graph_objects as go

from styles import apply_expander_style

apply_expander_style()


# ==========================================
# THE REAL NUMBER SYSTEM
# Based on Abbott, Understanding Analysis
# Chapter 1
# ==========================================

st.title("The Real Number System")

st.markdown(r"""
Real analysis studies the behavior of functions,
sequences, and limits.

Before exploring these concepts, we must understand
the mathematical structure on which they are built:
the real number system.

What makes the real numbers particularly suitable
for analysis is not simply their arithmetic properties,
but also their order and completeness.
""")


# ==========================================
# COMMON PLOT SETTINGS
# ==========================================

def style_number_line(fig):

    fig.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        font=dict(color="#FFFFFF"),
        height=280,
        margin=dict(l=20, r=20, t=30, b=35),
        showlegend=False,
        xaxis=dict(
            gridcolor="#343A46",
            zeroline=False,
            title="Real number line"
        ),
        yaxis=dict(
            visible=False,
            range=[-0.8, 0.8],
            fixedrange=True
        )
    )

    return fig


# ==========================================
# 1. NUMBER SYSTEMS
# ==========================================

st.divider()

st.header("1. Introduction to Number Systems")

st.markdown(r"""
We begin with four fundamental number systems.
""")

st.latex(r"""
\begin{aligned}
\mathbb{N}&=\{1,2,3,\ldots\},\\[6pt]
\mathbb{Z}&=\{\ldots,-2,-1,0,1,2,\ldots\},\\[6pt]
\mathbb{Q}&=
\left\{
\frac{p}{q}:p,q\in\mathbb{Z},\ q\neq0
\right\}.
\end{aligned}
""")

st.markdown(r"""
The real numbers, denoted by $\mathbb{R}$,
include both rational and irrational numbers.

These number systems satisfy the following
inclusion relations:
""")

st.latex(r"""
\boxed{
\mathbb{N}\subsetneq
\mathbb{Z}\subsetneq
\mathbb{Q}\subsetneq
\mathbb{R}.
}
""")

number_systems_svg = """
<svg xmlns="http://www.w3.org/2000/svg"
     width="760" height="330" viewBox="0 0 760 330">

    <!-- Real numbers -->
    <rect x="10" y="10" width="740" height="310" rx="22"
          fill="#8B5CF6" fill-opacity="0.10"
          stroke="#8B5CF6" stroke-width="2"/>

    <!-- Rational numbers -->
    <rect x="35" y="60" width="550" height="235" rx="20"
          fill="#3B82F6" fill-opacity="0.10"
          stroke="#3B82F6" stroke-width="2"/>

    <!-- Integers -->
    <rect x="60" y="110" width="365" height="160" rx="18"
          fill="#14B8A6" fill-opacity="0.12"
          stroke="#14B8A6" stroke-width="2"/>

    <!-- Natural numbers -->
    <rect x="85" y="160" width="235" height="85" rx="14"
          fill="#22C55E" fill-opacity="0.16"
          stroke="#22C55E" stroke-width="2"/>

    <!-- Set labels -->
    <g font-family="Arial, sans-serif" font-weight="600">
        <text x="30" y="43" fill="#C4B5FD" font-size="21">
            ℝ — Real numbers
        </text>

        <text x="55" y="93" fill="#93C5FD" font-size="20">
            ℚ — Rational numbers
        </text>

        <text x="80" y="143" fill="#5EEAD4" font-size="20">
            ℤ — Integers
        </text>

        <text x="105" y="190" fill="#86EFAC" font-size="19">
            ℕ — Natural numbers
        </text>
    </g>

    <!-- Examples -->
    <g font-family="Arial, sans-serif"
       fill="#E5E7EB" font-size="20">

        <!-- Natural numbers -->
        <text x="110" y="224">1, 2, 3, 4, ...</text>

        <!-- Integers -->
        <text x="350" y="165">0</text>
        <text x="350" y="205">−3</text>
        <text x="350" y="245">−12</text>

        <!-- Rational numbers -->
        <text x="470" y="145">1/2</text>
        <text x="470" y="195">−3/4</text>
        <text x="470" y="245">7/3</text>

        <!-- Irrational numbers -->
        <text x="635" y="100">√2</text>
        <text x="635" y="155">π</text>
        <text x="635" y="210">e</text>
        <text x="635" y="265">−√3</text>

    </g>

</svg>
"""

left, center, right = st.columns([1, 4, 1])

with center:

    st.image(
        number_systems_svg,
        use_container_width=True
    )

    st.markdown(
        """
        <p style="text-align:center; color:#A0A0A0; font-size:14px;">
        The hierarchy of the fundamental number systems.
        </p>
        """,
        unsafe_allow_html=True
    )

st.markdown(r"""
The real numbers form an **ordered field**:
we can perform arithmetic operations and compare
numbers in a way that is compatible with those operations.

However, the rational numbers also possess these properties.

**Why, then, do we need the real numbers?**

One reason is that certain elementary equations
have no rational solution.
""")

st.latex(r"x^2=2.")

st.markdown(r"""
Although this equation has real solutions,
neither of them belongs to $\mathbb{Q}$.
""")


with st.expander(
    "Proof — The Irrationality of the Square Root of 2",
    expanded=False
):

    st.markdown(r"""
    We will prove that
    """)

    st.latex(r"\sqrt{2}\notin\mathbb{Q}.")

    st.markdown(r"""
    **Step 1 — Assume the opposite.**

    Suppose that $\sqrt{2}$ is rational.

    Then there exist positive integers $p$ and $q$
    with no common divisor greater than $1$ such that
    """)

    st.latex(r"""
    \sqrt{2}=\frac{p}{q}.
    """)

    st.markdown(r"""
    Squaring and rearranging gives
    """)

    st.latex(r"""
    p^2=2q^2.
    """)

    st.markdown(r"""
    **Step 2 — Examine the numerator.**

    Since $p^2$ is even, $p$ must also be even.
    Therefore, for some integer $k$,
    """)

    st.latex(r"p=2k.")

    st.markdown(r"""
    Substituting into the previous equation,
    """)

    st.latex(r"""
    \begin{aligned}
    4k^2&=2q^2,\\
    q^2&=2k^2.
    \end{aligned}
    """)

    st.markdown(r"""
    **Step 3 — Obtain a contradiction.**

    The last equation implies that $q^2$,
    and therefore $q$, is also even.

    Consequently, both $p$ and $q$ are divisible by $2$.

    This contradicts our assumption that the fraction
    was written in lowest terms.
    """)

    st.latex(r"""
    \boxed{\sqrt{2}\notin\mathbb{Q}.}
    """)

    st.markdown(r"$\square$")


st.markdown(r"""
The rational number system therefore does not contain
every number needed to describe elementary geometric
and algebraic relationships.

Later, we will identify a deeper property that
distinguishes $\mathbb{R}$ from $\mathbb{Q}$:
**completeness**.
""")


# ==========================================
# 2. ABSOLUTE VALUE AND DISTANCE
# ==========================================

st.divider()

st.header("2. Absolute Value and Distance")

st.markdown(r"""
The absolute value of a real number measures
its distance from the origin.
""")

st.latex(r"""
|x|=
\begin{cases}
x,&x\geq0,\\[4pt]
-x,&x<0.
\end{cases}
""")

st.markdown(r"""
More generally, the distance between two real numbers
$x$ and $y$ is given by
""")

st.latex(r"""
\boxed{d(x,y)=|x-y|.}
""")

st.markdown(r"""
This notion of distance will play a central role
in the definitions of convergence, limits,
and continuity.
""")


# ------------------------------------------
# Interactive distance visualization
# ------------------------------------------

st.subheader("Interactive Visualization — Distance")

left, right = st.columns([0.85, 1.25], gap="large")

with left:

    x = st.slider(
        "Choose x",
        min_value=-5.0,
        max_value=5.0,
        value=-2.0,
        step=0.1,
        key="real_distance_x"
    )

    y = st.slider(
        "Choose y",
        min_value=-5.0,
        max_value=5.0,
        value=3.0,
        step=0.1,
        key="real_distance_y"
    )

    distance = abs(x - y)

    st.markdown("**Current distance**")

    st.latex(
        rf"|{x:.1f}-({y:.1f})|={distance:.1f}"
    )

    st.markdown(r"""
    Distance is always nonnegative and does not
    depend on the order of the two points.
    """)

    st.latex(r"|x-y|=|y-x|.")


with right:

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=[-5.5, 5.5],
            y=[0, 0],
            mode="lines",
            line=dict(
                color="#888888",
                width=2
            ),
            hoverinfo="skip"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[x, y],
            y=[0, 0],
            mode="lines",
            line=dict(
                color="#FFB347",
                width=5
            ),
            hoverinfo="skip"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[x],
            y=[0],
            mode="markers+text",
            text=["x"],
            textposition="top center",
            marker=dict(
                size=13,
                color="#67D5CF"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[y],
            y=[0],
            mode="markers+text",
            text=["y"],
            textposition="bottom center",
            marker=dict(
                size=13,
                color="#FF5C7A"
            )
        )
    )

    fig = style_number_line(fig)

    fig.update_xaxes(
        range=[-5.5, 5.5],
        dtick=1
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False},
        key="real_distance_plot"
    )

    st.caption(
        "Orange: distance between the selected points."
    )

st.subheader("Absolute Value and Inequalities")

st.markdown(r"""
            For every $z\in\mathbb{R}$ and $\varepsilon>0$,
            we have the following equivalence:
                    """)

st.latex(r"""
            \boxed{
            |z|<\varepsilon
            \iff
            -\varepsilon<z<\varepsilon.
            }
        """)

with st.expander(
    "Proof — Absolute Value Inequality",
    expanded=False
):

    st.markdown(r"""
    We distinguish two cases according to
    the definition of absolute value.

    **Case 1: $z\geq0$.**

    Since $|z|=z$, we obtain
    """)

    st.latex(r"""
    \begin{aligned}
    |z|<\varepsilon
    &\iff z<\varepsilon\\[6pt]
    &\iff -\varepsilon<z<\varepsilon.
    \end{aligned}
    """)

    st.markdown(r"""
    The last equivalence holds because
    $-\varepsilon<0\leq z$.

    **Case 2: $z<0$.**

    Since $|z|=-z$, we obtain
    """)

    st.latex(r"""
    \begin{aligned}
    |z|<\varepsilon
    &\iff -z<\varepsilon\\[6pt]
    &\iff -\varepsilon<z\\[6pt]
    &\iff -\varepsilon<z<\varepsilon.
    \end{aligned}
    """)

    st.markdown(r"""
    The last equivalence holds because
    $z<0<\varepsilon$.

    Thus, in both cases,
    """)

    st.latex(r"""
    \boxed{
    |z|<\varepsilon
    \iff
    -\varepsilon<z<\varepsilon.
    }
    """)

    st.markdown(r"$\square$")


st.markdown(r"""
The analogous equivalence also holds
for non-strict inequalities:
""")

st.latex(r"""
|z|\leq\varepsilon
\iff
-\varepsilon\leq z\leq\varepsilon.
""")

st.markdown(r"""
Replacing $z$ with $x-a$, we obtain
another particularly useful equivalence:
""")

st.latex(r"""
\begin{aligned}
|x-a|<\varepsilon
&\iff -\varepsilon<x-a<\varepsilon\\[6pt]
&\iff a-\varepsilon<x<a+\varepsilon.
\end{aligned}
""")

st.latex(r"""
\boxed{
|x-a|<\varepsilon
\iff
a-\varepsilon<x<a+\varepsilon.
}
""")

st.markdown(r"""
This describes all points whose distance
from $a$ is less than $\varepsilon$.

We will frequently use this equivalence
when studying convergence, limits,
and continuity.
""")


# ------------------------------------------
# Triangle inequality
# ------------------------------------------

st.subheader("The Triangle Inequality")

st.markdown(r"""
One of the most frequently used inequalities
in mathematical analysis is the triangle inequality.

For every $x,y\in\mathbb{R}$,
""")

st.latex(r"""
\boxed{|x+y|\leq |x|+|y|.}
""")

st.markdown(r"""
In terms of distances, this means that traveling
directly from one point to another cannot be longer
than traveling through an intermediate point.
""")

st.latex(r"""
|x-z|\leq |x-y|+|y-z|.
""")


with st.expander(
    "Proof — Triangle Inequality",
    expanded=False
):

    st.markdown(r"""
    By the definition of absolute value,
    """)

    st.latex(r"""
    -|x|\leq x\leq |x|,
    """)

    st.latex(r"""
    -|y|\leq y\leq |y|.
    """)

    st.markdown(r"""
    Adding the corresponding inequalities yields
    """)

    st.latex(r"""
    -(|x|+|y|)
    \leq x+y
    \leq |x|+|y|.
    """)

    st.markdown(r"""
    Recall that for any $z\in\mathbb{R}$ and $a\geq0$,
    """)

    st.latex(r"""
    -a\leq z\leq a
    \iff
    |z|\leq a.
    """)

    st.markdown(r"""
    Applying this equivalence with
    """)

    st.latex(r"""
    z=x+y,\qquad a=|x|+|y|,
    """)

    st.markdown(r"""
    we obtain the desired inequality:
    """)

    st.latex(r"""
    \boxed{|x+y|\leq |x|+|y|.}
    """)

    st.markdown(r"$\square$")

# ==========================================
# 3. BOUNDEDNESS, SUPREMUM AND INFIMUM
# ==========================================

st.divider()

st.header("3. Boundedness, Supremum and Infimum")

st.markdown(r"""
Consider a nonempty set $A\subseteq\mathbb{R}$.

Instead of examining the individual elements of $A$,
we may ask whether the entire set lies below
or above a certain number.
""")


# ------------------------------------------
# Upper and lower bounds
# ------------------------------------------

st.subheader("Upper and Lower Bounds")

st.markdown(r"""
**Definition — Upper Bound**

A number $M\in\mathbb{R}$ is an upper bound of $A$ if
""")

st.latex(r"""
\boxed{
x\leq M
\qquad\forall x\in A.
}
""")

st.markdown(r"""
If such a number exists, we say that $A$
is **bounded above**.

**Definition — Lower Bound**

A number $m\in\mathbb{R}$ is a lower bound of $A$ if
""")

st.latex(r"""
\boxed{
m\leq x
\qquad\forall x\in A.
}
""")

st.markdown(r"""
If such a number exists, we say that $A$
is **bounded below**.

A set is called **bounded** if it is bounded
both above and below.

Equivalently, $A$ is bounded if there exists
a constant $C>0$ such that
""")

st.latex(r"""
|x|\leq C
\qquad\forall x\in A.
""")

st.markdown(r"""
Notice that an upper or lower bound does not
necessarily belong to the set itself.
""")


# ------------------------------------------
# Interactive boundedness
# ------------------------------------------

st.subheader("Interactive Visualization — Bounds")

st.markdown(r"""
Consider the open interval
""")

st.latex(r"A=(1,3).")

left, right = st.columns([0.85, 1.25], gap="large")

with left:

    m = st.slider(
        "Candidate lower bound (m)",
        min_value=0.0,
        max_value=4.0,
        value=0.5,
        step=0.1,
        key="real_lower_bound"
    )

    M = st.slider(
        "Candidate upper bound (M)",
        min_value=0.0,
        max_value=4.0,
        value=3.5,
        step=0.1,
        key="real_upper_bound"
    )

    lower_valid = m <= 1
    upper_valid = M >= 3

    if lower_valid:
        st.success(f"{m:.1f} is a lower bound.")
    else:
        st.error(f"{m:.1f} is not a lower bound.")

    if upper_valid:
        st.success(f"{M:.1f} is an upper bound.")
    else:
        st.error(f"{M:.1f} is not an upper bound.")

    st.markdown(r"""
    Try to find the largest possible lower bound
    and the smallest possible upper bound.
    """)


with right:

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=[-0.5, 4.5],
            y=[0, 0],
            mode="lines",
            line=dict(
                color="#888888",
                width=2
            ),
            hoverinfo="skip"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[1, 3],
            y=[0, 0],
            mode="lines",
            line=dict(
                color="#67D5CF",
                width=7
            ),
            hoverinfo="skip"
        )
    )

    # Open endpoints

    fig.add_trace(
        go.Scatter(
            x=[1, 3],
            y=[0, 0],
            mode="markers",
            marker=dict(
                size=14,
                color="#0E1117",
                line=dict(
                    color="#67D5CF",
                    width=3
                )
            ),
            hoverinfo="skip"
        )
    )

    # Lower bound candidate

    lower_color = (
        "#45D483" if lower_valid else "#FF5C7A"
    )

    fig.add_trace(
        go.Scatter(
            x=[m, m],
            y=[-0.5, -0.07],
            mode="lines+text",
            text=[f"m = {m:.1f}", ""],
            textposition="bottom center",
            textfont=dict(color=lower_color),
            line=dict(
                color=lower_color,
                width=3,
                dash="dash"
            )
        )
    )

    # Upper bound candidate

    upper_color = (
        "#45D483" if upper_valid else "#FF5C7A"
    )

    fig.add_trace(
        go.Scatter(
            x=[M, M],
            y=[0.07, 0.5],
            mode="lines+text",
            text=["", f"M = {M:.1f}"],
            textposition="top center",
            textfont=dict(color=upper_color),
            line=dict(
                color=upper_color,
                width=3,
                dash="dash"
            )
        )
    )

    fig = style_number_line(fig)

    fig.update_xaxes(
        range=[-0.5, 4.5],
        dtick=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False},
        key="real_bounds_plot"
    )

    st.caption(
        "Turquoise: the set A  |  "
        "Green: valid bound  |  Red: invalid bound"
    )


# ------------------------------------------
# Supremum and infimum
# ------------------------------------------

st.subheader("Supremum and Infimum")

st.markdown(r"""
A bounded set generally has infinitely many bounds.

However, two particular bounds are of special interest:
the smallest upper bound and the largest lower bound.

**Definition — Supremum**

A number $s\in\mathbb{R}$ is the supremum of $A$ if

1. $s$ is an upper bound of $A$.
2. $s$ is less than or equal to every upper bound of $A$.
""")

st.latex(r"""
\boxed{s=\sup A.}
""")

st.markdown(r"""
**Definition — Infimum**

A number $i\in\mathbb{R}$ is the infimum of $A$ if

1. $i$ is a lower bound of $A$.
2. $i$ is greater than or equal to every lower bound of $A$.
""")

st.latex(r"""
\boxed{i=\inf A.}
""")


with st.expander(
    "Proof — Uniqueness of the Supremum and Infimum",
    expanded=False
):

    st.markdown(r"""
    Suppose that both $s_1$ and $s_2$
    are suprema of $A$.

    Since $s_1$ is the least upper bound
    and $s_2$ is an upper bound,
    """)

    st.latex(r"s_1\leq s_2.")

    st.markdown(r"""
    Interchanging their roles gives
    """)

    st.latex(r"s_2\leq s_1.")

    st.markdown(r"""
    These two inequalities imply
    """)

    st.latex(r"""
    \boxed{s_1=s_2.}
    """)

    st.markdown(r"""
    The uniqueness of the infimum follows
    from the same argument with the inequalities reversed.

    $\square$
    """)


# ------------------------------------------
# Maximum and minimum
# ------------------------------------------

st.subheader("Maximum and Minimum")

st.markdown(r"""
The distinction between a supremum and a maximum
is whether the corresponding number belongs
to the set.

A maximum must be an element of $A$.
A supremum need not be.

Similarly, a minimum must belong to $A$,
whereas an infimum need not.
""")

st.latex(r"""
\begin{aligned}
\max A&=\sup A
&&\text{if }\sup A\in A,\\[6pt]
\min A&=\inf A
&&\text{if }\inf A\in A.
\end{aligned}
""")


with st.expander(
    "Worked Examples — Supremum and Infimum",
    expanded=False
):

    st.markdown("**Example 1 — Open Interval**")

    st.latex(r"A=(1,3).")

    st.latex(r"""
    \sup A=3,
    \qquad
    \inf A=1.
    """)

    st.markdown(r"""
    Neither endpoint belongs to the set.

    Therefore, $A$ has neither a maximum
    nor a minimum.
    """)

    st.divider()

    st.markdown("**Example 2 — Closed Interval**")

    st.latex(r"B=[1,3].")

    st.latex(r"""
    \sup B=\max B=3,
    """)

    st.latex(r"""
    \inf B=\min B=1.
    """)

    st.markdown(r"""
    Both endpoints belong to the set.
    """)

    st.divider()

    st.markdown("**Example 3 — An Infinite Discrete Set**")

    st.latex(r"""
    C=
    \left\{
    \frac{1}{n}:n\in\mathbb{N}
    \right\}.
    """)

    st.latex(r"""
    C=
    \left\{
    1,\frac12,\frac13,\frac14,\ldots
    \right\}.
    """)

    st.latex(r"""
    \sup C=\max C=1,
    \qquad
    \inf C=0.
    """)

    st.markdown(r"""
    The set has no minimum because $0\notin C$.

    The terms can nevertheless be made arbitrarily
    close to zero. We will justify this property
    using the Archimedean property in Section 5.
    """)


# ------------------------------------------
# Supremum characterization
# ------------------------------------------

st.subheader("Characterization of the Supremum")

st.markdown(r"""
The definition of the supremum tells us that
it is the smallest upper bound.

An equivalent characterization describes how
closely elements of the set can approach it.
""")

st.markdown(r"""
**Lemma.**

Let $A\subseteq\mathbb{R}$ be nonempty,
and suppose that $s$ is an upper bound of $A$.

Then
""")

st.latex(r"""
\boxed{
s=\sup A
\iff
\forall\varepsilon>0,\
\exists a\in A:
s-\varepsilon<a.
}
""")

st.markdown(r"""
Since $s$ is already an upper bound,
the condition can also be written as
""")

st.latex(r"""
s-\varepsilon<a\leq s.
""")

st.markdown(r"""
In other words, no matter how small
$\varepsilon$ is chosen, there must be
an element of $A$ within that distance
below or at the supremum.
""")


with st.expander(
    "Proof — Characterization of the Supremum",
    expanded=False
):

    st.markdown(r"""
    **Forward direction.**

    Suppose that $s=\sup A$ and choose
    an arbitrary $\varepsilon>0$.

    Since
    """)

    st.latex(r"s-\varepsilon<s,")

    st.markdown(r"""
    the number $s-\varepsilon$ cannot be
    an upper bound of $A$.

    Otherwise, $s$ would not be the smallest
    upper bound.

    Hence there exists an element $a\in A$
    satisfying
    """)

    st.latex(r"s-\varepsilon<a.")

    st.divider()

    st.markdown(r"""
    **Reverse direction.**

    Suppose that $s$ is an upper bound and that
    """)

    st.latex(r"""
    \forall\varepsilon>0,\
    \exists a\in A:
    s-\varepsilon<a.
    """)

    st.markdown(r"""
    Let $b<s$ be arbitrary.

    Choose
    """)

    st.latex(r"\varepsilon=s-b>0.")

    st.markdown(r"""
    By assumption, there exists $a\in A$ such that
    """)

    st.latex(r"""
    \begin{aligned}
    s-\varepsilon&<a,\\
    s-(s-b)&<a,\\
    b&<a.
    \end{aligned}
    """)

    st.markdown(r"""
    Consequently, $b$ cannot be an upper bound.

    Since $b<s$ was arbitrary, no number smaller
    than $s$ can be an upper bound of $A$.

    As $s$ itself is an upper bound,
    it must be the smallest one.
    """)

    st.latex(r"""
    \boxed{s=\sup A.}
    """)

    st.markdown(r"$\square$")


st.markdown(r"""
An analogous characterization holds
for the infimum.

If $i$ is a lower bound of a nonempty set $A$, then
""")

st.latex(r"""
\boxed{
i=\inf A
\iff
\forall\varepsilon>0,\
\exists a\in A:
a<i+\varepsilon.
}
""")


# ------------------------------------------
# Interactive supremum characterization
# ------------------------------------------

st.subheader(
    "Interactive Visualization — Approaching the Supremum"
)

st.markdown(r"""
Consider again the set $A=(1,3)$, with supremum $s=3$.

We can always find an element of $A$
between $s-\varepsilon$ and $s$.
""")

left, right = st.columns([0.85, 1.25], gap="large")

with left:

    epsilon = st.slider(
        "Choose ε",
        min_value=0.05,
        max_value=1.5,
        value=0.5,
        step=0.05,
        key="real_sup_epsilon"
    )

    s = 3.0

    threshold = s - epsilon

    a = s - epsilon / 2

    st.markdown("**Current values**")

    st.latex(rf"s={s:.2f}")

    st.latex(rf"\varepsilon={epsilon:.2f}")

    st.latex(
        rf"a=s-\frac{{\varepsilon}}{{2}}"
        rf"={a:.3f}"
    )

    st.latex(
        rf"{threshold:.3f}"
        rf"<{a:.3f}"
        rf"<{s:.3f}"
    )

    st.markdown(r"""
    Even when $\varepsilon$ becomes very small,
    an element satisfying the required
    inequality still exists.
    """)


with right:

    fig = go.Figure()

    fig.add_vrect(
        x0=threshold,
        x1=s,
        fillcolor="#45D483",
        opacity=0.18,
        line_width=0
    )

    fig.add_trace(
        go.Scatter(
            x=[0.5, 3.5],
            y=[0, 0],
            mode="lines",
            line=dict(
                color="#888888",
                width=2
            ),
            hoverinfo="skip"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[1, 3],
            y=[0, 0],
            mode="lines",
            line=dict(
                color="#67D5CF",
                width=6
            ),
            hoverinfo="skip"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[1, 3],
            y=[0, 0],
            mode="markers",
            marker=dict(
                size=13,
                color="#0E1117",
                line=dict(
                    color="#67D5CF",
                    width=3
                )
            ),
            hoverinfo="skip"
        )
    )

    fig.add_vline(
        x=threshold,
        line_color="#FFB347",
        line_dash="dash",
        line_width=2
    )

    fig.add_vline(
        x=s,
        line_color="#FF5C7A",
        line_width=2
    )

    fig.add_annotation(
        x=threshold,
        y=0.52,
        text="s − ε",
        showarrow=False,
        font=dict(color="#FFB347")
    )

    fig.add_annotation(
        x=s,
        y=-0.5,
        text="s",
        showarrow=False,
        font=dict(color="#FF5C7A")
    )

    fig.add_trace(
        go.Scatter(
            x=[a],
            y=[0],
            mode="markers",
            marker=dict(
                size=14,
                color="#45D483"
            ),
            name="Selected element"
        )
    )

    fig.add_annotation(
        x=a,
        y=0,
        text="a",
        showarrow=True,
        arrowhead=2,
        arrowcolor="#45D483",
        font=dict(color="#45D483"),
        ax=-25,
        ay=45
    )

    fig = style_number_line(fig)

    fig.update_xaxes(
        range=[0.5, 3.5],
        dtick=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False},
        key="real_supremum_plot"
    )

    st.caption(
        "Green region: points between s − ε and s."
    )


# ==========================================
# 4. THE AXIOM OF COMPLETENESS
# ==========================================

st.divider()

st.header("4. The Axiom of Completeness")

st.markdown(r"""
We have defined the supremum of a set.

However, the definition alone does not guarantee
that such a number actually exists.

The real number system possesses a fundamental
property that provides this guarantee.
""")

st.info(
    "Axiom of Completeness: Every nonempty subset "
    "of the real numbers that is bounded above "
    "has a least upper bound in the real numbers."
)

st.latex(r"""
\boxed{
\begin{gathered}
A\subseteq\mathbb{R},\qquad A\neq\varnothing,\\
A\text{ bounded above}
\end{gathered}
\quad\Longrightarrow\quad
\exists\sup A\in\mathbb{R}.
}
""")

st.markdown(r"""
Completeness is a fundamental property that
distinguishes the real numbers from the rational numbers.

It guarantees that every nonempty set of real numbers
that is bounded above has a least upper bound.

We will see why this property is essential
when studying the convergence of sequences.
""")


# ------------------------------------------
# Failure of completeness in Q
# ------------------------------------------

st.subheader("Why the Rational Numbers Are Not Complete")

st.markdown(r"""
Consider the following subset of rational numbers:
""")

st.latex(r"""
A=
\left\{
q\in\mathbb{Q}:
q>0,\ q^2<2
\right\}.
""")

st.markdown(r"""
The set is nonempty because $1\in A$.

It is also bounded above, for example by $2$.

When considered as a subset of the real numbers,
its least upper bound is
""")

st.latex(r"\sup_{\mathbb{R}}A=\sqrt{2}.")

st.markdown(r"""
This follows from the density of the rational numbers,
which we will establish in the next section.

However, we have already proved that
""")

st.latex(r"\sqrt{2}\notin\mathbb{Q}.")

st.markdown(r"""
In fact, every rational upper bound of $A$
is strictly greater than $\sqrt{2}$, and another
rational upper bound can be found between it
and $\sqrt{2}$.

Consequently, there is no least rational upper bound.
""")

st.latex(r"""
\boxed{
A\text{ has no supremum in }\mathbb{Q}.
}
""")

st.markdown(r"""
This example illustrates what is missing
from the rational number system.

The rational numbers are not complete,
even though they are densely distributed
along the real number line.
""")


# ------------------------------------------
# Existence of infimum
# ------------------------------------------

st.subheader("Existence of the Infimum")

st.markdown(r"""
The completeness axiom is formulated in terms
of upper bounds.

However, it also guarantees the existence
of greatest lower bounds.

**Theorem.**

Every nonempty subset of $\mathbb{R}$
that is bounded below has an infimum
in $\mathbb{R}$.
""")


with st.expander(
    "Proof — Existence of the Infimum",
    expanded=False
):

    st.markdown(r"""
    Let $A\subseteq\mathbb{R}$ be nonempty
    and bounded below.

    Define the reflected set
    """)

    st.latex(r"""
    B=-A=\{-a:a\in A\}.
    """)

    st.markdown(r"""
    Since $A$ is bounded below, there exists
    $m\in\mathbb{R}$ such that
    """)

    st.latex(r"m\leq a\qquad\forall a\in A.")

    st.markdown(r"""
    Multiplying by $-1$ gives
    """)

    st.latex(r"-a\leq-m\qquad\forall a\in A.")

    st.markdown(r"""
    Thus, $-m$ is an upper bound of $B$.

    Since $B$ is nonempty and bounded above,
    the completeness axiom guarantees that
    """)

    st.latex(r"s=\sup B")

    st.markdown(r"""
    exists.

    Set $i=-s$.

    Because $s$ is an upper bound of $B$,
    """)

    st.latex(r"""
    -a\leq s
    \qquad\forall a\in A.
    """)

    st.markdown(r"""
    Equivalently,
    """)

    st.latex(r"""
    i=-s\leq a
    \qquad\forall a\in A.
    """)

    st.markdown(r"""
    Hence $i$ is a lower bound of $A$.

    Now let $l$ be any lower bound of $A$.

    Then $-l$ is an upper bound of $B$.

    Since $s$ is the least upper bound of $B$,
    """)

    st.latex(r"s\leq-l.")

    st.markdown(r"""
    Therefore,
    """)

    st.latex(r"l\leq-s=i.")

    st.markdown(r"""
    Thus, $i$ is greater than or equal to
    every lower bound of $A$.

    We conclude that
    """)

    st.latex(r"""
    \boxed{
    \inf A=-\sup(-A).
    }
    """)

    st.markdown(r"$\square$")


# ==========================================
# 5. ARCHIMEDEAN PROPERTY AND DENSITY
# ==========================================

st.divider()

st.header("5. The Archimedean Property and Density")

st.markdown(r"""
Completeness has several important consequences.

Two of them will be particularly useful throughout
our study of mathematical analysis.
""")


# ------------------------------------------
# Archimedean property
# ------------------------------------------

st.subheader("The Archimedean Property")

st.markdown(r"""
No matter how large a real number is,
there is always a natural number greater than it.

**Theorem.**

For every real number $x$, there exists
a natural number $n$ such that
""")

st.latex(r"""
\boxed{
\forall x\in\mathbb{R},\
\exists n\in\mathbb{N}:
n>x.
}
""")


with st.expander(
    "Proof — The Archimedean Property",
    expanded=False
):

    st.markdown(r"""
    Suppose, for contradiction, that
    $\mathbb{N}$ is bounded above.

    Since $\mathbb{N}$ is nonempty,
    the completeness axiom implies that
    """)

    st.latex(r"s=\sup\mathbb{N}")

    st.markdown(r"""
    exists in $\mathbb{R}$.

    Because
    """)

    st.latex(r"s-1<s,")

    st.markdown(r"""
    the number $s-1$ cannot be an upper bound
    of $\mathbb{N}$.

    Therefore, there exists $n\in\mathbb{N}$ such that
    """)

    st.latex(r"s-1<n.")

    st.markdown(r"""
    Adding $1$ to both sides gives
    """)

    st.latex(r"s<n+1.")

    st.markdown(r"""
    But $n+1$ is also a natural number.

    This contradicts the assumption that $s$
    is an upper bound of $\mathbb{N}$.

    Therefore, $\mathbb{N}$ is not bounded above.
    """)

    st.latex(r"""
    \boxed{
    \forall x\in\mathbb{R},\
    \exists n\in\mathbb{N}:n>x.
    }
    """)

    st.markdown(r"$\square$")


st.markdown(r"""
**An important consequence.**

For every positive real number $\varepsilon$,
there exists a natural number $n$ such that
""")

st.latex(r"""
\boxed{
0<\frac{1}{n}<\varepsilon.
}
""")

st.markdown(r"""
Indeed, applying the Archimedean property to
$x=1/\varepsilon$, we can choose $n$ satisfying
""")

st.latex(r"""
n>\frac{1}{\varepsilon}.
""")

st.markdown(r"""
Taking reciprocals yields the desired inequality.

This result will be especially useful when
studying the convergence of sequences.
""")


# ------------------------------------------
# Density of rational numbers
# ------------------------------------------

st.subheader("Density of Rational Numbers")

st.markdown(r"""
Although the rational number system is not complete,
the rational numbers are distributed densely
throughout the real number line.

**Theorem.**

Between any two distinct real numbers,
there exists a rational number.
""")

st.latex(r"""
\boxed{
\forall x,y\in\mathbb{R},\quad
x<y
\Longrightarrow
\exists q\in\mathbb{Q}:
x<q<y.
}
""")


with st.expander(
    "Proof — Density of Rational Numbers",
    expanded=False
):
    st.markdown(r"""
    Since $y-x>0$, we apply the previously established
    consequence of the Archimedean property with
    $\varepsilon=y-x$.

    Hence, there exists $n\in\mathbb{N}$ such that
    """)
    
    st.latex(r"""
    \frac{1}{n}<y-x.
    """)

    st.markdown(r"""
    Multiplying by $n$ gives
    """)

    st.latex(r"1<n(y-x).")

    st.markdown(r"""
    Therefore,
    """)

    st.latex(r"nx+1<ny.")

    st.markdown(r"""
    Now choose the integer
    """)

    st.latex(r"m=\lfloor nx\rfloor+1.")

    st.markdown(r"""
    Here, $\lfloor t\rfloor$ denotes the greatest
    integer not exceeding $t$.

    By the defining property of the floor function,
    """)

    st.latex(r"""
    nx<m\leq nx+1.
    """)

    st.markdown(r"""
    Combining the inequalities, we obtain
    """)

    st.latex(r"""
    nx<m\leq nx+1<ny.
    """)

    st.markdown(r"""
    Dividing by $n>0$ yields
    """)

    st.latex(r"""
    x<\frac{m}{n}<y.
    """)

    st.markdown(r"""
    Since $m$ and $n$ are integers and $n\neq0$,
    the number $m/n$ is rational.
    """)

    st.latex(r"""
    \boxed{
    x<q<y,
    \qquad q=\frac{m}{n}\in\mathbb{Q}.
    }
    """)

    st.markdown(r"$\square$")

# ------------------------------------------
# Density of irrational numbers
# ------------------------------------------

st.subheader("Density of Irrational Numbers")

st.markdown(r"""
Interestingly, the irrational numbers are also
dense in the real numbers.

Between any two distinct real numbers,
there is always an irrational number.
""")

st.latex(r"""
\boxed{
x<y
\Longrightarrow
\exists z\in\mathbb{R}\setminus\mathbb{Q}:
x<z<y.
}
""")


with st.expander(
    "Proof — Density of Irrational Numbers",
    expanded=False
):

    st.markdown(r"""
    Let $x<y$.

    Subtracting $\sqrt{2}$ from both sides,
    """)

    st.latex(r"""
    x-\sqrt{2}<y-\sqrt{2}.
    """)

    st.markdown(r"""
    By the density of rational numbers,
    there exists $q\in\mathbb{Q}$ such that
    """)

    st.latex(r"""
    x-\sqrt{2}<q<y-\sqrt{2}.
    """)

    st.markdown(r"""
    Adding $\sqrt{2}$ yields
    """)

    st.latex(r"""
    x<q+\sqrt{2}<y.
    """)

    st.markdown(r"""
    The number $q+\sqrt{2}$ is irrational.

    Indeed, if it were rational, then subtracting
    the rational number $q$ would imply
    that $\sqrt{2}$ is rational.

    This is a contradiction.

    Hence,
    """)

    st.latex(r"""
    \boxed{
    x<z<y,
    \qquad
    z=q+\sqrt{2}\notin\mathbb{Q}.
    }
    """)

    st.markdown(r"$\square$")

# ==========================================
# 6. BEYOND THE THEORY
# ==========================================

st.divider()

st.header("6. Beyond the Theory")

st.subheader("What Does It Mean for Two Sets to Have the Same Size?")

st.markdown(r"""
For finite sets, the answer is familiar:
two sets have the same size if they contain
the same number of elements.

But there is another way to express this idea:

**Two sets have the same size if their elements
can be paired up perfectly.**

In other words, every element of the first set
is matched with exactly one element of the second set,
and every element of the second set is matched as well.

This idea remains meaningful even for infinite sets.
""")

st.markdown(r"""
### A finite example
""")

st.markdown(r"""
The two sets below both have five elements.
We can see this by pairing the elements one by one.
""")

finite_pairing_svg = """
<svg xmlns="http://www.w3.org/2000/svg"
     width="900" height="320" viewBox="0 0 900 320">

    <!-- Left ellipse -->
    <ellipse cx="210" cy="160" rx="90" ry="120"
             fill="#3B82F6" fill-opacity="0.10"
             stroke="#3B82F6" stroke-width="2.5"/>

    <!-- Right ellipse -->
    <ellipse cx="690" cy="160" rx="90" ry="120"
             fill="#8B5CF6" fill-opacity="0.10"
             stroke="#8B5CF6" stroke-width="2.5"/>

    <!-- Labels -->
    <text x="175" y="35" fill="#93C5FD"
          font-size="24" font-family="Arial" font-weight="700">
        Set A
    </text>

    <text x="655" y="35" fill="#C4B5FD"
          font-size="24" font-family="Arial" font-weight="700">
        Set B
    </text>

    <!-- Left points -->
    <circle cx="210" cy="70" r="12" fill="#67D5CF"/>
    <circle cx="170" cy="120" r="12" fill="#67D5CF"/>
    <circle cx="250" cy="160" r="12" fill="#67D5CF"/>
    <circle cx="180" cy="200" r="12" fill="#67D5CF"/>
    <circle cx="240" cy="230" r="12" fill="#67D5CF"/>

    <!-- Right points -->
    <circle cx="690" cy="70" r="12" fill="#FFB347"/>
    <circle cx="650" cy="120" r="12" fill="#FFB347"/>
    <circle cx="730" cy="160" r="12" fill="#FFB347"/>
    <circle cx="660" cy="200" r="12" fill="#FFB347"/>
    <circle cx="720" cy="230" r="12" fill="#FFB347"/>

    <!-- Arrows -->
    <line x1="222" y1="70" x2="678" y2="70"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="678,70 668,64 668,76"
             fill="#E5E7EB"/>

    <line x1="182" y1="120" x2="638" y2="120"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="638,120 628,114 628,126"
             fill="#E5E7EB"/>

    <line x1="262" y1="160" x2="718" y2="160"
          stroke="#E5E7EB" stroke-width="2.2"/>
      <polygon points="718,160 708,154 708,166"
             fill="#E5E7EB"/>

    <line x1="192" y1="200" x2="648" y2="200"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="648,200 638,194 638,206"
             fill="#E5E7EB"/>

    <line x1="252" y1="230" x2="708" y2="230"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="708,230 698,224 698,236"
             fill="#E5E7EB"/>

    </svg>
"""

left, center, right = st.columns([1, 5, 1])

with center:
    st.image(finite_pairing_svg, use_container_width=True)

    st.latex(r"\boxed{|A|=|B|=5.}")

st.markdown(r"""
The important observation is that we do not need
to count the elements individually to compare
the sizes of the two sets.

Instead, we can describe the pairing using
a function
""")

st.latex(r"f:A\to B.")

st.markdown(r"""
However, not every function provides a perfect pairing.

For a pairing to be perfect, two conditions
must be satisfied:

- No two distinct elements of $A$ can be paired
  with the same element of $B$.
- Every element of $B$ must be paired with
  an element of $A$.

These two conditions lead us to two fundamental
properties of functions: **injectivity** and
**surjectivity**.
""")


# ------------------------------------------
# Injectivity
# ------------------------------------------

st.markdown("#### Injectivity (One-to-One)")

left, right = st.columns([1.2, 1], gap="large")

with left:

    st.markdown(r"""
    The first condition ensures that different elements
    of $A$ have different images in $B$.

    A function $f:A\to B$ satisfying this condition
    is called **injective**.
    """)

    st.latex(r"""
    \boxed{
    f(a_1)=f(a_2)\implies a_1=a_2
    }
    """)

    st.markdown(r"""
    for every $a_1,a_2\in A$.

    Injectivity prevents two distinct elements
    from sharing the same partner.

    However, some elements of $B$ may still
    be left unmatched.

    The figure on the right illustrates a function
    that is **not injective**.
    """)

with right:

    injective_svg = """
    <svg xmlns="http://www.w3.org/2000/svg"
         width="520" height="280" viewBox="0 0 520 280">

        <defs>
            <marker id="arrow-white"
                    markerWidth="7" markerHeight="7"
                    refX="7" refY="3.5"
                    orient="auto">
                <polygon points="0,0 7,3.5 0,7"
                         fill="#E5E7EB"/>
            </marker>

            <marker id="arrow-red"
                    markerWidth="7" markerHeight="7"
                    refX="7" refY="3.5"
                    orient="auto">
                <polygon points="0,0 7,3.5 0,7"
                         fill="#FF5C7A"/>
            </marker>
        </defs>

        <!-- Sets -->

        <ellipse cx="120" cy="145" rx="70" ry="105"
                 fill="#3B82F6" fill-opacity="0.10"
                 stroke="#3B82F6" stroke-width="2.5"/>

        <ellipse cx="400" cy="145" rx="70" ry="105"
                 fill="#8B5CF6" fill-opacity="0.10"
                 stroke="#8B5CF6" stroke-width="2.5"/>

        <!-- Labels -->

        <text x="120" y="30" text-anchor="middle"
              fill="#93C5FD" font-size="24"
              font-family="Arial" font-weight="700">A</text>

        <text x="400" y="30" text-anchor="middle"
              fill="#C4B5FD" font-size="24"
              font-family="Arial" font-weight="700">B</text>

        <!-- Arrows -->

        <line x1="130" y1="85" x2="390" y2="100"
              stroke="#E5E7EB" stroke-width="2"
              marker-end="url(#arrow-white)"/>

        <line x1="130" y1="145" x2="390" y2="185"
              stroke="#FF5C7A" stroke-width="2.5"
              marker-end="url(#arrow-red)"/>

        <line x1="130" y1="205" x2="390" y2="195"
              stroke="#FF5C7A" stroke-width="2.5"
              marker-end="url(#arrow-red)"/>

        <!-- Elements of A -->

        <circle cx="120" cy="85" r="10" fill="#67D5CF"/>
        <circle cx="120" cy="145" r="10" fill="#67D5CF"/>
        <circle cx="120" cy="205" r="10" fill="#67D5CF"/>

        <!-- Elements of B -->

        <circle cx="400" cy="100" r="10" fill="#FFB347"/>
        <circle cx="400" cy="190" r="10" fill="#FFB347"/>

        <!-- Highlighted common image -->

        <circle cx="400" cy="190" r="16"
                fill="none"
                stroke="#FF5C7A" stroke-width="2.5"/>

    </svg>
    """

    st.image(
    injective_svg.strip(),
    use_container_width=True
    )

    st.markdown(
        """
        <p style="text-align:center; color:#FF5C7A;
                  font-size:16px; font-weight:600;">
            Not injective
        </p>
        <p style="text-align:center; color:#A0A0A0;
                  font-size:14px;">
            Two distinct elements have the same image.
        </p>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------
# Surjectivity
# ------------------------------------------

st.markdown("#### Surjectivity (Onto)")

left, right = st.columns([1.2, 1], gap="large")

with left:

    st.markdown(r"""
    The second condition ensures that every element
    of $B$ has at least one partner in $A$.

    A function $f:A\to B$ satisfying this condition
    is called **surjective**.
    """)

    st.latex(r"""
    \boxed{
    \forall b\in B,\quad
    \exists a\in A:\ f(a)=b.
    }
    """)

    st.markdown(r"""
    Surjectivity ensures that no element of $B$
    is left unmatched.

    However, several elements of $A$ may still
    share the same partner.

    The figure on the right illustrates a function
    that is **not surjective**.
    """)

with right:

    surjective_svg = """
    <svg xmlns="http://www.w3.org/2000/svg"
         width="520" height="280" viewBox="0 0 520 280">

        <defs>
            <marker id="arrow-surj"
                    markerWidth="7" markerHeight="7"
                    refX="7" refY="3.5"
                    orient="auto">
                <polygon points="0,0 7,3.5 0,7"
                         fill="#E5E7EB"/>
            </marker>
        </defs>

        <!-- Sets -->

        <ellipse cx="120" cy="145" rx="70" ry="105"
                 fill="#3B82F6" fill-opacity="0.10"
                 stroke="#3B82F6" stroke-width="2.5"/>

        <ellipse cx="400" cy="145" rx="70" ry="105"
                 fill="#8B5CF6" fill-opacity="0.10"
                 stroke="#8B5CF6" stroke-width="2.5"/>

        <!-- Labels -->

        <text x="120" y="30" text-anchor="middle"
              fill="#93C5FD" font-size="24"
              font-family="Arial" font-weight="700">A</text>

        <text x="400" y="30" text-anchor="middle"
              fill="#C4B5FD" font-size="24"
              font-family="Arial" font-weight="700">B</text>

        <!-- Arrows -->

        <line x1="130" y1="100" x2="390" y2="85"
              stroke="#E5E7EB" stroke-width="2"
              marker-end="url(#arrow-surj)"/>

        <line x1="130" y1="190" x2="390" y2="145"
              stroke="#E5E7EB" stroke-width="2"
              marker-end="url(#arrow-surj)"/>

        <!-- Elements of A -->

        <circle cx="120" cy="100" r="10" fill="#67D5CF"/>
        <circle cx="120" cy="190" r="10" fill="#67D5CF"/>

        <!-- Elements of B -->

        <circle cx="400" cy="85" r="10" fill="#FFB347"/>
        <circle cx="400" cy="145" r="10" fill="#FFB347"/>
        <circle cx="400" cy="205" r="10" fill="#FFB347"/>

        <!-- Highlighted unmatched element -->

        <circle cx="400" cy="205" r="16"
                fill="none"
                stroke="#FF5C7A" stroke-width="2.5"/>

    </svg>
    """

    st.image(
    surjective_svg.strip(),
    use_container_width=True
    )

    st.markdown(
        """
        <p style="text-align:center; color:#FF5C7A;
                  font-size:16px; font-weight:600;">
            Not surjective
        </p>
        <p style="text-align:center; color:#A0A0A0;
                  font-size:14px;">
            An element of B has no preimage.
        </p>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------
# Bijectivity
# ------------------------------------------

st.markdown("#### Bijectivity")

st.markdown(r"""
What happens if both conditions are satisfied?

Injectivity guarantees that every element of $B$
has at most one partner in $A$, while surjectivity
guarantees that it has at least one.

Together, they ensure that every element of $B$
has exactly one partner in $A$.

A function that is both injective and surjective
is called a **bijection**.
""")

st.latex(r"""
\boxed{
\text{Bijective}
\iff
\text{Injective and Surjective}.
}
""")

st.markdown(r"""
We have therefore found a precise mathematical
way to describe a perfect pairing.

This allows us to introduce a notion of size
that does not depend on counting the elements
of a set.
""")


# ------------------------------------------
# Cardinality
# ------------------------------------------

st.markdown("#### Cardinality")

st.info(
    "Two sets have the same cardinality if and only if "
    "there exists a bijection between them."
)

st.latex(r"""
\boxed{
|A|=|B|
\iff
\exists\text{ a bijection }f:A\to B.
}
""")

st.markdown(r"""
For finite sets, cardinality agrees with the
usual number of elements.

The remarkable feature of this definition is
that it also applies to infinite sets.

But does our intuition about the sizes of finite
sets remain valid when we move to infinite sets?

Let us explore a surprising example.
""")

# ------------------------------------------
# INTEGERS AND EVEN INTEGERS
# ------------------------------------------

st.subheader("A Surprising Infinite Example")

st.markdown(r"""
Now let us compare the set of all integers
""")

st.latex(r"""
\mathbb{Z}=\{\ldots,-2,-1,0,1,2,\ldots\}
""")

st.markdown(r"""
with the set of all even integers
""")

st.latex(r"""
2\mathbb{Z}=\{\ldots,-4,-2,0,2,4,\ldots\}.
""")

st.markdown(r"""
At first sight, it seems that $2\mathbb{Z}$ should be
smaller, because it is only a subset of $\mathbb{Z}$.

But consider the function
""")

st.latex(r"""
\boxed{f:\mathbb{Z}\to 2\mathbb{Z},\qquad f(n)=2n.}
""")

st.markdown(r"""
Each integer is paired with exactly one even integer,
and every even integer appears in this way.
""")

integers_even_svg = """
<svg xmlns="http://www.w3.org/2000/svg"
     width="950" height="420" viewBox="0 0 950 420">

    <!-- Left ellipse -->
    <ellipse cx="240" cy="210" rx="125" ry="165"
             fill="#14B8A6" fill-opacity="0.10"
             stroke="#14B8A6" stroke-width="2.5"/>

    <!-- Right ellipse -->
    <ellipse cx="710" cy="210" rx="125" ry="165"
             fill="#F59E0B" fill-opacity="0.10"
             stroke="#F59E0B" stroke-width="2.5"/>

    <!-- Labels -->
    <text x="208" y="38" fill="#5EEAD4"
          font-size="28" font-family="Arial" font-weight="700">
        ℤ
    </text>

    <text x="662" y="38" fill="#FCD34D"
          font-size="28" font-family="Arial" font-weight="700">
        2ℤ
    </text>

    <!-- Left points and labels -->
    <circle cx="240" cy="90" r="12" fill="#67D5CF"/>
    <circle cx="240" cy="150" r="12" fill="#67D5CF"/>
    <circle cx="240" cy="210" r="12" fill="#67D5CF"/>
    <circle cx="240" cy="270" r="12" fill="#67D5CF"/>
    <circle cx="240" cy="330" r="12" fill="#67D5CF"/>

    <text x="195" y="97" fill="#E5E7EB" font-size="24" font-family="Arial">−2</text>
    <text x="195" y="157" fill="#E5E7EB" font-size="24" font-family="Arial">−1</text>
    <text x="205" y="217" fill="#E5E7EB" font-size="24" font-family="Arial">0</text>
    <text x="205" y="277" fill="#E5E7EB" font-size="24" font-family="Arial">1</text>
    <text x="205" y="337" fill="#E5E7EB" font-size="24" font-family="Arial">2</text>

    <!-- Right points and labels -->
    <circle cx="710" cy="90" r="12" fill="#FFB347"/>
    <circle cx="710" cy="150" r="12" fill="#FFB347"/>
    <circle cx="710" cy="210" r="12" fill="#FFB347"/>
    <circle cx="710" cy="270" r="12" fill="#FFB347"/>
    <circle cx="710" cy="330" r="12" fill="#FFB347"/>

    <text x="735" y="97" fill="#E5E7EB" font-size="24" font-family="Arial">−4</text>
    <text x="735" y="157" fill="#E5E7EB" font-size="24" font-family="Arial">−2</text>
    <text x="735" y="217" fill="#E5E7EB" font-size="24" font-family="Arial">0</text>
    <text x="735" y="277" fill="#E5E7EB" font-size="24" font-family="Arial">2</text>
    <text x="735" y="337" fill="#E5E7EB" font-size="24" font-family="Arial">4</text>

    <!-- Arrows -->
    <line x1="252" y1="90" x2="698" y2="90"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="698,90 688,84 688,96"
             fill="#E5E7EB"/>

    <line x1="252" y1="150" x2="698" y2="150"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="698,150 688,144 688,156"
             fill="#E5E7EB"/>

    <line x1="252" y1="210" x2="698" y2="210"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="698,210 688,204 688,216"
             fill="#E5E7EB"/>

    <line x1="252" y1="270" x2="698" y2="270"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="698,270 688,264 688,276"
             fill="#E5E7EB"/>

    <line x1="252" y1="330" x2="698" y2="330"
          stroke="#E5E7EB" stroke-width="2.2"/>
    <polygon points="698,330 688,324 688,336"
             fill="#E5E7EB"/>

    <!-- Middle formula -->
    <text x="430" y="205" fill="#FFFFFF"
          font-size="28" font-family="Arial" font-weight="700">
        f(n) = 2n
    </text>

</svg>
"""

left, center, right = st.columns([1, 5, 1])

with center:
    st.image(integers_even_svg, use_container_width=True)

st.markdown(r"""
For example,
""")

st.latex(r"""
-2\mapsto -4,\qquad
-1\mapsto -2,\qquad
0\mapsto 0,\qquad
1\mapsto 2,\qquad
2\mapsto 4.
""")

st.markdown(r"""
This pairing never breaks down.

So even though $2\mathbb{Z}$ is a proper subset of $\mathbb{Z}$,
the two sets have the same cardinality.
""")

st.latex(r"""
\boxed{|\mathbb{Z}|=|2\mathbb{Z}|.}
""")

st.markdown(r"""
This is one of the first surprising features of infinity:

an infinite set can have the same size as one of its proper subsets.
""")

st.caption(
    "Reference: Stephen Abbott, Understanding Analysis, "
    "2nd Edition, Springer, 2015, Chapter 1."
)