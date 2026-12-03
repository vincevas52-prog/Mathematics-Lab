import streamlit as st
import numpy as np
import plotly.graph_objects as go

from styles import (
    apply_expander_style,
    apply_proof_style,
    proof_expander
)

apply_expander_style()
apply_proof_style()

# ==========================================
# SEQUENCES AND CONVERGENCE
# Based on Abbott, Understanding Analysis
# Sections 2.2–2.4
# ==========================================

st.title("Sequences and Convergence")

st.markdown(r"""
One of the central ideas of mathematical analysis
is the concept of convergence.

In the previous chapter, we introduced the real
number system and its fundamental properties.

We will now use these results to study sequences
and understand what happens to their terms as
their indices become arbitrarily large.
""")


# ==========================================
# COMMON PLOT SETTINGS
# ==========================================

def style_sequence_plot(fig):

    fig.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        font=dict(color="#FFFFFF"),
        height=360,
        margin=dict(l=40, r=20, t=25, b=40),
        showlegend=False,
        xaxis=dict(
            title="Index (n)",
            gridcolor="#343A46",
            zeroline=False
        ),
        yaxis=dict(
            title="Sequence value",
            gridcolor="#343A46",
            zerolinecolor="#666666"
        )
    )

    return fig


# ==========================================
# 1. INTRODUCTION TO SEQUENCES
# ==========================================

st.divider()

st.header("1. Introduction to Sequences")

st.markdown(r"""
A sequence is an ordered collection of elements.

Unlike a set, a sequence has a specified order,
and its elements may occur more than once.

For example,
""")

st.latex(r"""
1,\frac12,\frac13,\frac14,\ldots
""")

st.markdown(r"""
is a sequence whose $n$-th term is given by
""")

st.latex(r"a_n=\frac1n.")

st.markdown(r"""
**Definition — Real Sequence**

A real sequence is a function from the natural
numbers to the real numbers:
""")

st.latex(r"""
\boxed{
a:\mathbb{N}\to\mathbb{R},
\qquad n\mapsto a_n.
}
""")

st.markdown(r"""
We usually denote a sequence by $(a_n)$ or,
more explicitly, by $(a_n)_{n=1}^{\infty}$.

The number $a_n$ is called the $n$-th term
of the sequence.
""")


# ------------------------------------------
# Interactive visualization
# ------------------------------------------

st.subheader("Interactive Visualization — Sequences")

left, right = st.columns([0.85, 1.25], gap="large")

with left:

    sequence_choice = st.radio(
        "Choose a sequence",
        [
            "Reciprocal sequence",
            "Alternating sequence",
            "Increasing sequence"
        ],
        key="sequence_intro_choice"
    )

    num_terms = st.slider(
        "Number of displayed terms",
        min_value=5,
        max_value=50,
        value=20,
        step=1,
        key="sequence_intro_terms"
    )

    n = np.arange(1, num_terms + 1)

    if sequence_choice == "Reciprocal sequence":

        values = 1 / n

        st.latex(r"a_n=\frac1n.")

        st.markdown(r"""
        The terms become increasingly close
        to zero as $n$ increases.
        """)

    elif sequence_choice == "Alternating sequence":

        values = (-1.0)**n

        st.latex(r"a_n=(-1)^n.")

        st.markdown(r"""
        The terms alternate between $-1$ and $1$.
        They do not approach a single value.
        """)

    else:

        values = n

        st.latex(r"a_n=n.")

        st.markdown(r"""
        The terms grow without bound
        as $n$ increases.
        """)


with right:

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=n,
            y=values,
            mode="markers",
            marker=dict(
                size=9,
                color="#67D5CF"
            ),
            hovertemplate=(
                "n = %{x}<br>"
                "aₙ = %{y:.5f}"
                "<extra></extra>"
            )
        )
    )

    fig = style_sequence_plot(fig)

    fig.update_xaxes(
        range=[0, num_terms + 1]
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False},
        key="sequence_intro_plot"
    )

    st.caption(
        "Each point represents one term of the sequence."
    )


st.markdown(r"""
These examples illustrate three different types
of limiting behavior.

We now introduce a precise mathematical definition
that distinguishes sequences approaching a finite
value from those that do not.
""")


# ==========================================
# 2. CONVERGENCE AND DIVERGENCE
# ==========================================

st.divider()

st.header("2. Convergence and Divergence")

st.markdown(r"""
Intuitively, a sequence converges to a number $a$
if its terms eventually become arbitrarily close
to $a$ and remain close to it.

To make this idea precise, we must describe
what we mean by being arbitrarily close.

Recall from the previous chapter that
""")

st.latex(r"""
|a_n-a|<\varepsilon
\iff
a-\varepsilon<a_n<a+\varepsilon.
""")

st.markdown(r"""
For a sequence to converge to $a$, its terms
must eventually remain inside this interval,
regardless of how small $\varepsilon>0$ is chosen.
""")


st.subheader("The Definition of Convergence")

st.markdown(r"""
**Definition.**

A sequence $(a_n)$ converges to $a\in\mathbb{R}$
if for every $\varepsilon>0$, there exists
$N\in\mathbb{N}$ such that
""")

st.latex(r"""
\boxed{
n\geq N
\implies
|a_n-a|<\varepsilon.
}
""")

st.markdown(r"""
Equivalently, using quantifiers,
""")

st.latex(r"""
\boxed{
\forall\varepsilon>0,\
\exists N\in\mathbb{N},\
\forall n\geq N:
|a_n-a|<\varepsilon.
}
""")

st.markdown(r"""
In this case, we write
""")

st.latex(r"""
\lim_{n\to\infty}a_n=a,
\qquad\text{or simply}\qquad
a_n\to a.
""")

st.markdown(r"""
The number $a$ is called the **limit** of the sequence.

Notice that the index $N$ may depend on the
chosen value of $\varepsilon$.

Generally, a smaller tolerance may require
a larger value of $N$.

A sequence that does not converge to any real
number is called **divergent**.
""")


# ------------------------------------------
# Interactive epsilon-N visualization
# ------------------------------------------

st.subheader("Interactive Visualization — Convergence")

st.markdown(r"""
Consider the sequence
""")

st.latex(r"""
a_n=\frac{(-1)^n}{n},
\qquad a=0.
""")

st.markdown(r"""
Choose a tolerance $\varepsilon$ and an index $N$.

The convergence condition is satisfied for this
choice if every term with index $n\geq N$
lies strictly between $-\varepsilon$ and
$\varepsilon$.
""")

left, right = st.columns([0.85, 1.25], gap="large")

with left:

    epsilon = st.slider(
        "Choose ε",
        min_value=0.05,
        max_value=0.60,
        value=0.25,
        step=0.01,
        key="sequence_epsilon"
    )

    N = st.slider(
        "Choose N",
        min_value=1,
        max_value=35,
        value=5,
        step=1,
        key="sequence_N"
    )

    # Integer arithmetic avoids numerical problems
    # at the boundary of the epsilon interval.

    epsilon_units = int(round(100 * epsilon))

    required_N = 100 // epsilon_units + 1

    valid_N = N >= required_N

    st.markdown("**Current values**")

    st.latex(
        rf"\varepsilon={epsilon:.2f}"
    )

    st.latex(
        rf"N={N}"
    )

    st.latex(
        rf"|a_N|=\frac{{1}}{{{N}}}"
        rf"\approx {1/N:.4f}"
    )

    if valid_N:

        st.success(
            "The convergence condition is satisfied."
        )

    else:

        st.error(
            "The convergence condition is not satisfied."
        )

    st.markdown("**Smallest suitable index**")

    st.latex(
        rf"N_{{\min}}={required_N}"
    )


with right:

    n = np.arange(1, 41)

    values = (-1.0)**n / n

    colors = []

    for k in n:

        if k < N:

            colors.append("#60A5FA")

        elif k * epsilon_units > 100:

            colors.append("#45D483")

        else:

            colors.append("#FF5C7A")

    fig = go.Figure()

    # Epsilon neighborhood

    fig.add_hrect(
        y0=-epsilon,
        y1=epsilon,
        fillcolor="#45D483",
        opacity=0.12,
        line_width=0
    )

    # Upper and lower boundaries

    fig.add_hline(
        y=epsilon,
        line_color="#45D483",
        line_dash="dash",
        line_width=2
    )

    fig.add_hline(
        y=-epsilon,
        line_color="#45D483",
        line_dash="dash",
        line_width=2
    )

    # Limit

    fig.add_hline(
        y=0,
        line_color="#FFFFFF",
        line_width=1.5
    )

    # Selected index

    fig.add_vline(
        x=N,
        line_color="#FFB347",
        line_dash="dash",
        line_width=2
    )

    fig.add_annotation(
        x=N,
        y=1.05,
        text=f"N = {N}",
        showarrow=False,
        font=dict(color="#FFB347")
    )

    fig.add_annotation(
        x=39,
        y=epsilon,
        text="+ε",
        showarrow=False,
        yshift=12,
        font=dict(color="#45D483")
    )

    fig.add_annotation(
        x=39,
        y=-epsilon,
        text="−ε",
        showarrow=False,
        yshift=-12,
        font=dict(color="#45D483")
    )

    # Sequence terms

    fig.add_trace(
        go.Scatter(
            x=n,
            y=values,
            mode="markers",
            marker=dict(
                size=9,
                color=colors
            ),
            hovertemplate=(
                "n = %{x}<br>"
                "aₙ = %{y:.5f}"
                "<extra></extra>"
            )
        )
    )

    fig = style_sequence_plot(fig)

    fig.update_xaxes(
        range=[0, 42],
        dtick=5
    )

    fig.update_yaxes(
        range=[-1.15, 1.15]
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False},
        key="sequence_convergence_plot"
    )

    st.caption(
        "Blue: terms before N  |  "
        "Green: terms satisfying the condition  |  "
        "Pink: terms violating the condition"
    )


st.markdown(r"""
Let us understand how to choose a suitable index $N$.

Given $\varepsilon>0$, our goal is to ensure that
""")

st.latex(r"""
|a_n-0|<\varepsilon
\qquad\forall n\geq N.
""")

st.markdown(r"""
For our particular sequence,
""")

st.latex(r"""
|a_n-0|
=
\left|\frac{(-1)^n}{n}\right|
=
\frac1n.
""")

st.markdown(r"""
Notice that $1/n$ decreases as $n$ increases.

Therefore, if the term with index $N$ satisfies
""")

st.latex(r"""
\frac1N<\varepsilon,
""")

st.markdown(r"""
then every subsequent term also satisfies
the required inequality, because
""")

st.latex(r"""
\boxed{
|a_n|=\frac1n\leq\frac1N<\varepsilon
\qquad\forall n\geq N.
}
""")

st.markdown(r"""
Thus, we only need to find an index $N$ such that
$1/N<\varepsilon$.

The Archimedean property guarantees that such
an index exists for every $\varepsilon>0$.

Consequently, the sequence converges to zero.
""")

st.latex(r"""
\boxed{
\lim_{n\to\infty}\frac{(-1)^n}{n}=0.
}
""")


# ------------------------------------------
# Examples of convergence and divergence
# ------------------------------------------

st.subheader("Examples of Convergence and Divergence")


with proof_expander(
    "Example 1 — Proving Convergence",
    difficulty=1.5,
    expanded=False
):

    st.markdown(r"""
    We will prove that
    """)

    st.latex(r"""
    \lim_{n\to\infty}\frac1n=0.
    """)

    st.markdown(r"""
    Let $\varepsilon>0$ be arbitrary.

    By the consequence of the Archimedean property
    established in the previous chapter, there
    exists $N\in\mathbb{N}$ such that
    """)

    st.latex(r"""
    \frac1N<\varepsilon.
    """)

    st.markdown(r"""
    Then, for every $n\geq N$,
    """)

    st.latex(r"""
    \left|\frac1n-0\right|
    =
    \frac1n
    \leq
    \frac1N
    <
    \varepsilon.
    """)

    st.markdown(r"""
    Thus, the definition of convergence is satisfied.
    """)

    st.latex(r"""
    \boxed{
    \lim_{n\to\infty}\frac1n=0.
    }
    """)

    st.markdown(r"$\square$")


with proof_expander(
    "Example 2 — Proving Divergence",
    difficulty=2,
    expanded=False
):

    st.markdown(r"""
    Consider the sequence
    """)

    st.latex(r"a_n=(-1)^n.")

    st.markdown(r"""
    Suppose, for contradiction, that $a_n\to a$
    for some $a\in\mathbb{R}$.

    Choose $\varepsilon=1$ and distinguish two cases.

    **Case 1: $a\geq0$.**

    For every odd $n$,
    """)

    st.latex(r"""
    |a_n-a|=|-1-a|=1+a\geq1.
    """)

    st.markdown(r"""
    **Case 2: $a<0$.**

    For every even $n$,
    """)

    st.latex(r"""
    |a_n-a|=|1-a|=1-a>1.
    """)

    st.markdown(r"""
    In both cases, regardless of how large $N$ is,
    there exists an index $n\geq N$ such that
    """)

    st.latex(r"""
    |a_n-a|\geq\varepsilon.
    """)

    st.markdown(r"""
    This contradicts the definition of convergence.

    Therefore,
    """)

    st.latex(r"""
    \boxed{((-1)^n)\text{ is divergent}.}
    """)

    st.markdown(r"$\square$")


# ------------------------------------------
# Uniqueness of the limit
# ------------------------------------------

st.subheader("Uniqueness of the Limit")

st.markdown(r"""
Can a sequence converge to two different numbers?

The following theorem shows that this is impossible.

**Theorem.**

If a sequence converges, its limit is unique.
""")

st.latex(r"""
\boxed{
a_n\to a
\quad\text{and}\quad
a_n\to b
\implies
a=b.
}
""")


with proof_expander(
    "Proof — Uniqueness of the Limit",
    difficulty=2,
    expanded=False
):

    st.markdown(r"""
    Suppose that $a_n\to a$ and $a_n\to b$.

    Let $\varepsilon>0$ be arbitrary.

    Since $a_n\to a$, there exists $N_1$ such that
    """)

    st.latex(r"""
    |a_n-a|<\frac{\varepsilon}{2}
    \qquad\forall n\geq N_1.
    """)

    st.markdown(r"""
    Similarly, since $a_n\to b$, there exists
    $N_2$ such that
    """)

    st.latex(r"""
    |a_n-b|<\frac{\varepsilon}{2}
    \qquad\forall n\geq N_2.
    """)

    st.markdown(r"""
    Choose
    """)

    st.latex(r"N=\max\{N_1,N_2\}.")

    st.markdown(r"""
    For every $n\geq N$, both inequalities hold.

    Using the triangle inequality,
    """)

    st.latex(r"""
    \begin{aligned}
    |a-b|
    &=|(a-a_n)+(a_n-b)|\\[4pt]
    &\leq |a-a_n|+|a_n-b|\\[4pt]
    &<\frac{\varepsilon}{2}
    +\frac{\varepsilon}{2}\\[4pt]
    &=\varepsilon.
    \end{aligned}
    """)

    st.markdown(r"""
    Since $\varepsilon>0$ was arbitrary,
    the nonnegative number $|a-b|$ must be zero.

    Otherwise, choosing $\varepsilon=|a-b|$
    would give a contradiction.
    """)

    st.latex(r"""
    \boxed{a=b.}
    """)

    st.markdown(r"$\square$")


# ==========================================
# 3. BOUNDEDNESS OF SEQUENCES
# ==========================================

st.divider()

st.header("3. Boundedness of Sequences")

st.markdown(r"""
Recall the notion of boundedness introduced
in the previous chapter.

A sequence $(a_n)$ is bounded if the set
of its values
""")

st.latex(r"""
A=\{a_n:n\in\mathbb{N}\}
""")

st.markdown(r"""
is bounded.

Equivalently, a sequence is bounded if
there exists a constant $M>0$ such that
""")

st.latex(r"""
\boxed{
|a_n|\leq M
\qquad\forall n\in\mathbb{N}.
}
""")

st.markdown(r"""
**Theorem.**

Every convergent real sequence is bounded.
""")


with proof_expander(
    "Proof — Convergent Sequences Are Bounded",
    difficulty=2.5,
    expanded=False
):

    st.markdown(r"""
    Suppose that $a_n\to a$.

    Choosing $\varepsilon=1$, there exists
    $N\in\mathbb{N}$ such that
    """)

    st.latex(r"""
    |a_n-a|<1
    \qquad\forall n\geq N.
    """)

    st.markdown(r"""
    By the triangle inequality,
    """)

    st.latex(r"""
    \begin{aligned}
    |a_n|
    &=|(a_n-a)+a|\\[4pt]
    &\leq |a_n-a|+|a|\\[4pt]
    &<1+|a|.
    \end{aligned}
    """)

    st.markdown(r"""
    Therefore, all terms with index $n\geq N$
    are bounded by $1+|a|$.

    Only finitely many terms remain:
    """)

    st.latex(r"""
    a_1,a_2,\ldots,a_{N-1}.
    """)

    st.markdown(r"""
    Define
    """)

    st.latex(r"""
    M=\max\{1+|a|,|a_1|,
    \ldots,|a_{N-1}|\}.
    """)

    st.markdown(r"""
    If $N=1$, the maximum consists only
    of $1+|a|$.

    By construction, $M$ bounds every term
    of the sequence.
    """)

    st.latex(r"""
    \boxed{
    |a_n|\leq M
    \qquad\forall n\in\mathbb{N}.
    }
    """)

    st.markdown(r"""
    Hence, $(a_n)$ is bounded.

    $\square$
    """)


st.info(
    "Every convergent sequence is bounded, "
    "but a bounded sequence need not converge."
)

st.markdown(r"""
Indeed, the sequence
""")

st.latex(r"a_n=(-1)^n")

st.markdown(r"""
is bounded because
""")

st.latex(r"|a_n|=1\qquad\forall n\in\mathbb{N}.")

st.markdown(r"""
However, we have already proved that it diverges.

Boundedness is therefore a necessary, but not
sufficient, condition for convergence.
""")


# ==========================================
# 4. ALGEBRA OF LIMITS
# ==========================================

st.divider()

st.header("4. Algebra of Limits")

st.markdown(r"""
The definition of convergence allows us to prove
several useful rules for calculating limits.

These rules make it possible to determine the
limits of more complicated sequences from
simpler ones.

**Theorem — Algebraic Limit Theorem**

Suppose that
""")

st.latex(r"""
a_n\to a,
\qquad
b_n\to b.
""")

st.markdown(r"""
Then, for every constant $c\in\mathbb{R}$,
""")

st.latex(r"""
\boxed{
\begin{aligned}
a_n+b_n&\to a+b,\\[6pt]
ca_n&\to ca,\\[6pt]
a_n-b_n&\to a-b,\\[6pt]
a_nb_n&\to ab,\\[6pt]
\frac{a_n}{b_n}&\to\frac ab,
\qquad b\neq0.
\end{aligned}
}
""")

st.markdown(r"""
In the quotient rule, the terms of the denominator
are nonzero for all sufficiently large $n$,
as we will establish in the proof.
""")


# ------------------------------------------
# Proof of algebraic limit theorem
# ------------------------------------------

with proof_expander(
    "Proof — Algebraic Limit Theorem",
    difficulty=3.5,
    expanded=False
):

    # SUM

    st.markdown("**1. Sum Rule**")

    st.markdown(r"""
    Let $\varepsilon>0$.

    Since $a_n\to a$ and $b_n\to b$,
    we can choose an index $N$ sufficiently
    large so that, for every $n\geq N$,
    """)

    st.latex(r"""
    |a_n-a|<\frac{\varepsilon}{2},
    \qquad
    |b_n-b|<\frac{\varepsilon}{2}.
    """)

    st.markdown(r"""
    By the triangle inequality,
    """)

    st.latex(r"""
    \begin{aligned}
    |(a_n+b_n)-(a+b)|
    &=|(a_n-a)+(b_n-b)|\\[4pt]
    &\leq |a_n-a|+|b_n-b|\\[4pt]
    &<\varepsilon.
    \end{aligned}
    """)

    st.latex(r"""
    \boxed{a_n+b_n\to a+b.}
    """)


    # SCALAR MULTIPLICATION

    st.divider()

    st.markdown("**2. Scalar Multiplication**")

    st.markdown(r"""
    If $c=0$, the result is immediate.

    Suppose that $c\neq0$.

    Given $\varepsilon>0$, convergence of
    $(a_n)$ guarantees an index $N$ such that
    """)

    st.latex(r"""
    |a_n-a|<\frac{\varepsilon}{|c|}
    \qquad\forall n\geq N.
    """)

    st.markdown(r"""
    Consequently,
    """)

    st.latex(r"""
    \begin{aligned}
    |ca_n-ca|
    &=|c||a_n-a|\\[4pt]
    &<|c|\frac{\varepsilon}{|c|}\\[4pt]
    &=\varepsilon.
    \end{aligned}
    """)

    st.latex(r"\boxed{ca_n\to ca.}")


    # DIFFERENCE

    st.divider()

    st.markdown("**3. Difference Rule**")

    st.markdown(r"""
    Applying the scalar multiplication rule
    with $c=-1$ gives
    """)

    st.latex(r"-b_n\to-b.")

    st.markdown(r"""
    The sum rule then implies
    """)

    st.latex(r"""
    \boxed{
    a_n-b_n=a_n+(-b_n)\to a-b.
    }
    """)


    # PRODUCT

    st.divider()

    st.markdown("**4. Product Rule**")

    st.markdown(r"""
    Since $(a_n)$ converges, it is bounded.

    Hence, there exists $M>0$ such that
    """)

    st.latex(r"""
    |a_n|\leq M
    \qquad\forall n\in\mathbb{N}.
    """)

    st.markdown(r"""
    We begin by rewriting the difference:
    """)

    st.latex(r"""
    \begin{aligned}
    a_nb_n-ab
    &=a_nb_n-a_nb+a_nb-ab\\[4pt]
    &=a_n(b_n-b)+b(a_n-a).
    \end{aligned}
    """)

    st.markdown(r"""
    Applying the triangle inequality gives
    """)

    st.latex(r"""
    \begin{aligned}
    |a_nb_n-ab|
    &\leq |a_n||b_n-b|+|b||a_n-a|\\[4pt]
    &\leq M|b_n-b|+|b||a_n-a|.
    \end{aligned}
    """)

    st.markdown(r"""
    Let $\varepsilon>0$.

    By convergence, we can choose $N$
    sufficiently large so that, for every
    $n\geq N$,
    """)

    st.latex(r"""
    |a_n-a|<
    \frac{\varepsilon}{M+|b|},
    """)

    st.latex(r"""
    |b_n-b|<
    \frac{\varepsilon}{M+|b|}.
    """)

    st.markdown(r"""
    Substituting these estimates yields
    """)

    st.latex(r"""
    \begin{aligned}
    |a_nb_n-ab|
    &<
    M\frac{\varepsilon}{M+|b|}
    +
    |b|\frac{\varepsilon}{M+|b|}\\[6pt]
    &=\varepsilon.
    \end{aligned}
    """)

    st.latex(r"\boxed{a_nb_n\to ab.}")


    # QUOTIENT

    st.divider()

    st.markdown("**5. Quotient Rule**")

    st.markdown(r"""
    Suppose that
    """)

    st.latex(r"""
    a_n\to a,\qquad b_n\to b,\qquad b\neq0.
    """)

    st.markdown(r"""
    We first prove that
    """)

    st.latex(r"""
    \frac{1}{b_n}\to\frac{1}{b}.
    """)

    st.markdown(r"""
    Since $b_n\to b$ and $b\neq0$, there exists
    $N_1\in\mathbb{N}$ such that
    """)

    st.latex(r"""
    |b_n-b|<\frac{|b|}{2}
    \qquad\forall n\geq N_1.
    """)

    st.markdown(r"""
    By the triangle inequality,
    """)

    st.latex(r"""
    |b|=|(b-b_n)+b_n|
    \leq |b-b_n|+|b_n|.
    """)

    st.markdown(r"""
    Rearranging gives
    """)

    st.latex(r"""
    |b_n|
    \geq |b|-|b-b_n|
    >\frac{|b|}{2}>0.
    """)

    st.markdown(r"""
    Thus, $b_n\neq0$ for every $n\geq N_1$,
    and taking reciprocals yields
    """)

    st.latex(r"""
    \frac{1}{|b_n|}<\frac{2}{|b|}.
    """)

    st.markdown(r"""
    We can now estimate the difference between
    the reciprocals:
    """)

    st.latex(r"""
    \begin{aligned}
    \left|\frac{1}{b_n}-\frac{1}{b}\right|
    &=
    \frac{|b-b_n|}{|b_n||b|}\\[6pt]
    &\leq
    \frac{2}{|b|^2}|b_n-b|.
    \end{aligned}
    """)

    st.markdown(r"""
    Let $\varepsilon>0$ be arbitrary.

    Since $b_n\to b$, there exists
    $N_2\in\mathbb{N}$ such that
    """)

    st.latex(r"""
    |b_n-b|<
    \frac{\varepsilon|b|^2}{2}
    \qquad\forall n\geq N_2.
    """)

    st.markdown(r"""
    Choose
    """)

    st.latex(r"""
    N=\max\{N_1,N_2\}.
    """)

    st.markdown(r"""
    Then, for every $n\geq N$, both estimates
    hold simultaneously. Therefore,
    """)

    st.latex(r"""
    \begin{aligned}
    \left|\frac{1}{b_n}-\frac{1}{b}\right|
    &\leq
    \frac{2}{|b|^2}|b_n-b|\\[6pt]
    &<
    \frac{2}{|b|^2}
    \cdot
    \frac{\varepsilon|b|^2}{2}\\[6pt]
    &=\varepsilon.
    \end{aligned}
    """)

    st.markdown(r"""
    By the definition of convergence,
    """)

    st.latex(r"""
    \boxed{
    \frac{1}{b_n}\to\frac{1}{b}.
    }
    """)

    st.markdown(r"""
    Finally, applying the previously established
    product rule, we obtain
    """)

    st.latex(r"""
    \boxed{
    \frac{a_n}{b_n}
    =
    a_n\cdot\frac{1}{b_n}
    \longrightarrow
    a\cdot\frac{1}{b}
    =
    \frac{a}{b}.
    }
    """)

    st.markdown(r"$\square$")

# ------------------------------------------
# Sample calculation
# ------------------------------------------

with st.expander(
    "Sample Calculation — Applying the Limit Rules",
    expanded=False
):

    st.markdown(r"""
    Determine the limit
    """)

    st.latex(r"""
    \lim_{n\to\infty}
    \frac{3n+2}{2n-1}.
    """)

    st.markdown(r"""
    Since $n\geq1$, we can multiply the numerator
    and denominator by $1/n$ without changing
    the value of the fraction:
    """)

    st.latex(r"""
    \begin{aligned}
    \frac{3n+2}{2n-1}
    &=
    \frac{3n+2}{2n-1}
    \cdot\frac{\frac1n}{\frac1n}\\[8pt]
    &=
    \frac{(3n+2)\cdot\frac1n}
    {(2n-1)\cdot\frac1n}\\[8pt]
    &=
    \frac{3+\frac2n}{2-\frac1n}.
    \end{aligned}
    """)

    st.markdown(r"""
    Since $1/n\to0$, the algebraic
    limit theorem gives
    """)

    st.latex(r"""
    \begin{aligned}
    \lim_{n\to\infty}
    \frac{3+\frac2n}{2-\frac1n}
    &=
    \frac{3+0}{2-0}\\[6pt]
    &=\frac32.
    \end{aligned}
    """)

    st.latex(r"""
    \boxed{
    \lim_{n\to\infty}
    \frac{3n+2}{2n-1}
    =
    \frac32.
    }
    """)


# ------------------------------------------
# Squeeze theorem
# ------------------------------------------

st.subheader("The Squeeze Theorem")

st.markdown(r"""
Sometimes a sequence is difficult to study
directly, but it can be bounded by two simpler
sequences.

**Theorem.**

Suppose that, for all sufficiently large $n$,
""")

st.latex(r"""
a_n\leq b_n\leq c_n.
""")

st.markdown(r"""
If both outer sequences converge to the
same limit,
""")

st.latex(r"""
a_n\to L,
\qquad
c_n\to L,
""")

st.markdown(r"""
then the middle sequence must also converge
to that limit.
""")

st.latex(r"""
\boxed{b_n\to L.}
""")


with proof_expander(
    "Proof — Squeeze Theorem",
    difficulty=1.5,
    expanded=False
):

    st.markdown(r"""
    Let $\varepsilon>0$.

    Since $a_n\to L$ and $c_n\to L$,
    for all sufficiently large $n$,
    """)

    st.latex(r"""
    L-\varepsilon<a_n<L+\varepsilon,
    """)

    st.latex(r"""
    L-\varepsilon<c_n<L+\varepsilon.
    """)

    st.markdown(r"""
    Choosing $n$ sufficiently large also ensures
    that $a_n\leq b_n\leq c_n$.

    Combining these inequalities gives
    """)

    st.latex(r"""
    L-\varepsilon
    <
    a_n
    \leq
    b_n
    \leq
    c_n
    <
    L+\varepsilon.
    """)

    st.markdown(r"""
    In particular,
    """)

    st.latex(r"""
    L-\varepsilon<b_n<L+\varepsilon.
    """)

    st.markdown(r"""
    Equivalently,
    """)

    st.latex(r"""
    |b_n-L|<\varepsilon.
    """)

    st.markdown(r"""
    This establishes convergence of $(b_n)$
    to $L$.
    """)

    st.latex(r"\boxed{b_n\to L.}")

    st.markdown(r"$\square$")


with st.expander(
    "Sample Calculation — Squeeze Theorem",
    expanded=False
):

    st.markdown(r"""
    Consider the sequence
    """)

    st.latex(r"""
    b_n=\frac{\sin n}{n}.
    """)

    st.markdown(r"""
    Since
    """)

    st.latex(r"""
    -1\leq\sin n\leq1,
    """)

    st.markdown(r"""
    we have
    """)

    st.latex(r"""
    -\frac1n
    \leq
    \frac{\sin n}{n}
    \leq
    \frac1n.
    """)

    st.markdown(r"""
    Both outer sequences converge to zero.

    Therefore, by the squeeze theorem,
    """)

    st.latex(r"""
    \boxed{
    \lim_{n\to\infty}
    \frac{\sin n}{n}=0.
    }
    """)


# ==========================================
# 5. MONOTONE SEQUENCES
# ==========================================

st.divider()

st.header("5. Monotone Sequences")

st.markdown(r"""
A particularly important class of sequences
consists of those whose terms consistently
move in one direction.

**Definition — Monotonically Increasing**

A sequence $(a_n)$ is monotonically increasing
(non-decreasing) if
""")

st.latex(r"""
\boxed{
a_n\leq a_{n+1}
\qquad\forall n\in\mathbb{N}.
}
""")

st.markdown(r"""
**Definition — Monotonically Decreasing**

A sequence $(a_n)$ is monotonically decreasing
(non-increasing) if
""")

st.latex(r"""
\boxed{
a_n\geq a_{n+1}
\qquad\forall n\in\mathbb{N}.
}
""")

st.markdown(r"""
A sequence is called monotone if it is either
monotonically increasing or monotonically
decreasing.

If the corresponding inequalities are strict,
we call the sequence strictly increasing
or strictly decreasing.
""")


# ------------------------------------------
# Monotone convergence theorem
# ------------------------------------------

st.subheader("The Monotone Convergence Theorem")

st.markdown(r"""
In general, boundedness alone does not guarantee
convergence.

However, if boundedness is combined with
monotonicity, convergence is guaranteed.

**Theorem.**

Every monotonically increasing sequence that
is bounded above converges, and
""")

st.latex(r"""
\boxed{
\lim_{n\to\infty}a_n
=
\sup\{a_n:n\in\mathbb{N}\}.
}
""")

st.markdown(r"""
Similarly, every monotonically decreasing
sequence that is bounded below converges, and
""")

st.latex(r"""
\boxed{
\lim_{n\to\infty}a_n
=
\inf\{a_n:n\in\mathbb{N}\}.
}
""")

st.markdown(r"""
This theorem reveals the importance of the
completeness axiom introduced in the previous
chapter.
""")


with proof_expander(
    "Proof — Monotone Convergence Theorem",
    difficulty=3.5,
    expanded=False
):

    st.markdown(r"""
    **Increasing case.**

    Suppose that $(a_n)$ is monotonically
    increasing and bounded above.

    Consider the nonempty set
    """)

    st.latex(r"""
    A=\{a_n:n\in\mathbb{N}\}.
    """)

    st.markdown(r"""
    Since $A$ is bounded above, the completeness
    axiom guarantees that
    """)

    st.latex(r"s=\sup A")

    st.markdown(r"""
    exists in $\mathbb{R}$.

    We will prove that $a_n\to s$.

    Let $\varepsilon>0$ be arbitrary.

    By the characterization of the supremum
    established in the previous chapter,
    there exists an element $a_N\in A$ such that
    """)

    st.latex(r"""
    s-\varepsilon<a_N\leq s.
    """)

    st.markdown(r"""
    Since the sequence is monotonically
    increasing, for every $n\geq N$,
    """)

    st.latex(r"""
    a_N\leq a_n.
    """)

    st.markdown(r"""
    Furthermore, $s$ is an upper bound of $A$,
    so $a_n\leq s$.

    Combining these inequalities gives
    """)

    st.latex(r"""
    s-\varepsilon<a_N\leq a_n\leq s.
    """)

    st.markdown(r"""
    Therefore,
    """)

    st.latex(r"""
    0\leq s-a_n<\varepsilon.
    """)

    st.markdown(r"""
    Since $a_n\leq s$, we obtain
    """)

    st.latex(r"""
    |a_n-s|=s-a_n<\varepsilon
    \qquad\forall n\geq N.
    """)

    st.markdown(r"""
    This is precisely the definition of convergence.
    """)

    st.latex(r"""
    \boxed{
    a_n\to s=\sup A.
    }
    """)

    st.divider()

    st.markdown(r"""
    **Decreasing case.**

    Suppose that $(a_n)$ is monotonically
    decreasing and bounded below.

    Define
    """)

    st.latex(r"b_n=-a_n.")

    st.markdown(r"""
    Then $(b_n)$ is monotonically increasing
    and bounded above.

    By the increasing case,
    """)

    st.latex(r"""
    b_n\to\sup\{-a_n:n\in\mathbb{N}\}.
    """)

    st.markdown(r"""
    Applying the scalar multiplication rule,
    and recalling the relationship between
    supremum and infimum, we obtain
    """)

    st.latex(r"""
    \begin{aligned}
    a_n=-b_n
    &\to-\sup\{-a_n:n\in\mathbb{N}\}\\[6pt]
    &=\inf\{a_n:n\in\mathbb{N}\}.
    \end{aligned}
    """)

    st.latex(r"""
    \boxed{
    a_n\to\inf A.
    }
    """)

    st.markdown(r"$\square$")


# ------------------------------------------
# Sample calculation
# ------------------------------------------

with st.expander(
    "Sample Calculation — A Monotone Sequence",
    expanded=False
):

    st.markdown(r"""
    Consider the sequence
    """)

    st.latex(r"""
    a_n=1-\frac1n.
    """)

    st.markdown(r"""
    To investigate monotonicity,
    calculate the difference between
    consecutive terms:
    """)

    st.latex(r"""
    \begin{aligned}
    a_{n+1}-a_n
    &=
    \left(1-\frac1{n+1}\right)
    -
    \left(1-\frac1n\right)\\[6pt]
    &=
    \frac1n-\frac1{n+1}\\[6pt]
    &=
    \frac1{n(n+1)}>0.
    \end{aligned}
    """)

    st.markdown(r"""
    Thus, $(a_n)$ is strictly increasing.

    Moreover,
    """)

    st.latex(r"""
    0\leq a_n<1.
    """)

    st.markdown(r"""
    Hence, the sequence is bounded above.

    The monotone convergence theorem guarantees
    that it converges.

    Using the algebraic limit theorem,
    its limit is
    """)

    st.latex(r"""
    \boxed{
    \lim_{n\to\infty}
    \left(1-\frac1n\right)=1.
    }
    """)

st.divider()

st.caption(
    "Reference: Stephen Abbott, Understanding Analysis, "
    "2nd Edition, Springer, 2015, Sections 2.2–2.4."
)