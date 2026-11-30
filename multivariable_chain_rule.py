import streamlit as st
from styles import apply_expander_style
apply_expander_style()

# Page configuration is defined in app.py.
# This module is loaded through st.navigation().

st.title("The Multivariable Chain Rule")
st.caption("Theory & Proof · Based on Folland, Advanced Calculus, §2.3")

st.markdown(
    "The chain rule explains how to differentiate a **composition** when "
    "one or several intermediate variables depend on other variables. "
    "Its central idea is that the derivative of a composition is the "
    "composition of the derivatives."
)

st.divider()

# ==========================================
# 1. MATHEMATICAL BACKGROUND
# ==========================================

st.header("1. Mathematical Background")

st.markdown(
    "Let $U\\subseteq\\mathbb{R}^n$ be open, let "
    "$f:U\\to\\mathbb{R}$, and suppose that a differentiable map "
    "$g$ takes its values in $U$. We want to study the composite function"
)
st.latex(r"\varphi = f\circ g,\qquad \varphi(t)=f(g(t)).")

st.markdown(
    "We begin with a single independent variable, "
    "then move to the general case with several independent variables."
)

st.markdown("**Differentiability is a linear approximation.** For a scalar-valued function:")
st.latex(
    r"f(b+v)=f(b)+\nabla f(b)\cdot v+r_f(v),"
)
st.latex(
    r"\lim_{v\to 0}\frac{r_f(v)}{\|v\|}=0."
)
st.markdown(
    "The chain rule follows by substituting the linear approximation "
    "of the inner function into that of the outer function."
)


st.subheader("Derivatives of Vector-Valued Functions")

st.markdown(r"""
Before introducing the multivariable chain rule, we briefly
recall how differentiation works for functions that map
a real variable into a vector space.

Consider a function

$$
g:\mathbb{R}\to\mathbb{R}^n,
\qquad
g(t)=
\begin{pmatrix}
g_1(t)\\
\vdots\\
g_n(t)
\end{pmatrix}.
$$

Its derivative is defined by the familiar limit

$$
g'(t)=
\lim_{h\to 0}
\frac{g(t+h)-g(t)}{h},
$$

where the limit is taken in $\mathbb{R}^n$.

This limit exists precisely when each component function
is differentiable. In that case,

$$
\boxed{
g'(t)=
\begin{pmatrix}
g_1'(t)\\
\vdots\\
g_n'(t)
\end{pmatrix}.
}
$$

Thus, differentiating a vector-valued function of one
variable simply means differentiating each component
separately.
""")

st.markdown(r"""
**Remark.** As in the scalar-valued case, differentiability
is equivalent to a characterization in terms of a remainder.

More precisely, $g:\mathbb{R}\to\mathbb{R}^n$ is differentiable
at $t$ if and only if there exists a vector $v\in\mathbb{R}^n$
such that

$$
g(t+h)=g(t)+hv+r(h),
$$

where $r(h)\in\mathbb{R}^n$ satisfies

$$
\lim_{h\to 0}\frac{\|r(h)\|}{|h|}=0.
$$

In this case, necessarily $v=g'(t)$.
""")


# ==========================================
# 2. CHAIN RULE I
# ==========================================

st.divider()
st.header("2. Chain Rule I — One Independent Variable")
st.markdown("**Theorem 2.26 (Folland).**")

st.markdown(
    "Suppose $g:I\\to U\\subseteq\\mathbb{R}^n$ is differentiable at "
    "$a\\in I$, and $f:U\\to\\mathbb{R}$ is differentiable at "
    "$b=g(a)$. Then $\\varphi=f\\circ g$ is differentiable at $a$, and"
)
st.latex(r"\boxed{\varphi'(a)=\nabla f(g(a))\cdot g'(a)}")

st.markdown("In coordinates, if $g(t)=(g_1(t),\\ldots,g_n(t))$:")
st.latex(
    r"\frac{d}{dt}f(g(t))="
    r"\sum_{j=1}^{n}\frac{\partial f}{\partial x_j}(g(t))\,g_j'(t)."
)


with st.expander("Proof — Chain Rule I (Folland, Theorem 2.26)", expanded=False):
    st.markdown("**Step 1. Write both differentiability expansions.**")
    st.latex(r"f(b+v)=f(b)+\nabla f(b)\cdot v+r_f(v),")
    st.latex(r"\frac{r_f(v)}{\|v\|}\longrightarrow 0\quad (v\to0).")
    st.latex(r"g(a+u)=b+u\,g'(a)+r_g(u),")
    st.latex(r"\frac{\|r_g(u)\|}{|u|}\longrightarrow 0\quad (u\to0).")

    
    st.markdown(r"""
**Step 2. Substitute the inner increment.**

Recall that $\varphi=f\circ g$ and $b=g(a)$.
By the definition of composition,

$$
\begin{aligned}
\varphi(a+u)-\varphi(a)
&=f(g(a+u))-f(g(a))\\
&=f(g(a+u))-f(b).
\end{aligned}
$$

Now define the increment of the inner function by

$$
\begin{aligned}
v(u)
&:=g(a+u)-g(a)\\
&=ug'(a)+r_g(u).
\end{aligned}
$$

Since $g(a+u)=b+v(u)$, we may apply the
differentiability expansion of $f$:

$$
\begin{aligned}
\varphi(a+u)-\varphi(a)
&=f(b+v(u))-f(b)\\[6pt]
&=\nabla f(b)\cdot v(u)+r_f(v(u))\\[6pt]
&=\nabla f(b)\cdot
\big(ug'(a)+r_g(u)\big)+r_f(v(u))\\[6pt]
&=u\nabla f(b)\cdot g'(a)\\
&\quad+\nabla f(b)\cdot r_g(u)
+r_f(v(u)).
\end{aligned}
$$

The first term is the desired linear contribution.
It remains to show that the other two terms,
after division by $u$, tend to zero.
""")

    
    
    st.markdown(r"""
**Step 3. Show that both remainder terms are negligible.**

We need to prove that both remainder terms, divided by $|u|$,
tend to zero as $u\to 0$.

**First remainder term.**

By the Cauchy–Schwarz inequality,

$$
\frac{|\nabla f(b)\cdot r_g(u)|}{|u|}
\leq
\|\nabla f(b)\|
\frac{\|r_g(u)\|}{|u|}
\longrightarrow 0,
$$

since the differentiability of $g$ guarantees that

$$
\lim_{u\to 0}\frac{\|r_g(u)\|}{|u|}=0.
$$

**Second remainder term.**

Recall that

$$
v(u)=ug'(a)+r_g(u).
$$

Our goal is to prove that

$$
\lim_{u\to 0}
\frac{|r_f(v(u))|}{|u|}=0.
$$

Whenever $v(u)\neq 0$, we can rewrite this expression
as a product:

$$
\boxed{
\frac{|r_f(v(u))|}{|u|}
=
\underbrace{
\frac{|r_f(v(u))|}{\|v(u)\|}
}_{\text{Term 1}}
\cdot
\underbrace{
\frac{\|v(u)\|}{|u|}
}_{\text{Term 2}}.
}
$$

We now examine the two factors separately.

**Term 1.**

The differentiability of $f$ at $b$ implies

$$
\lim_{v\to 0}
\frac{|r_f(v)|}{\|v\|}=0.
$$

Furthermore, since

$$
v(u)=ug'(a)+r_g(u),
$$

and both $ug'(a)\to 0$ and $r_g(u)\to 0$,
we have

$$
v(u)\longrightarrow 0
\qquad (u\to 0).
$$

Consequently,

$$
\boxed{
\frac{|r_f(v(u))|}{\|v(u)\|}
\longrightarrow 0
}
$$

whenever $v(u)\neq 0$.

**Term 2.**

Using the triangle inequality,

$$
\begin{aligned}
\|v(u)\|
&=\|ug'(a)+r_g(u)\|\\
&\leq |u|\|g'(a)\|+\|r_g(u)\|.
\end{aligned}
$$

Dividing by $|u|$, we obtain

$$
\frac{\|v(u)\|}{|u|}
\leq
\|g'(a)\|+
\frac{\|r_g(u)\|}{|u|}.
$$

Now recall that

$$
\lim_{u\to 0}
\frac{\|r_g(u)\|}{|u|}=0.
$$

By the definition of this limit, choosing
$\varepsilon=1$, there exists $\delta>0$ such that

$$
0<|u|<\delta
\quad\Longrightarrow\quad
\frac{\|r_g(u)\|}{|u|}<1.
$$

Hence, for all sufficiently small nonzero $u$,

$$
\boxed{
\frac{\|v(u)\|}{|u|}
\leq \|g'(a)\|+1.
}
$$

Thus, the second factor is bounded.

**Conclusion.**

Returning to our product,

$$
\frac{|r_f(v(u))|}{|u|}
=
\underbrace{
\frac{|r_f(v(u))|}{\|v(u)\|}
}_{\longrightarrow 0}
\cdot
\underbrace{
\frac{\|v(u)\|}{|u|}
}_{\text{bounded}}
\longrightarrow 0.
$$

If $v(u)=0$, then $r_f(0)=0$, so the original
expression is zero as well.

Therefore,

$$
\boxed{
\lim_{u\to 0}
\frac{|r_f(v(u))|}{|u|}=0.
}
$$

Both remainder terms are therefore negligible
after division by $u$.
""")


    st.markdown(r"""
**Step 4. Identify the derivative.**

Recall that $\varphi=f\circ g$. From Step 2, we obtained

$$
\begin{aligned}
\varphi(a+u)-\varphi(a)
&=
u\underbrace{
\big(\nabla f(b)\cdot g'(a)\big)
}_{\text{Linear coefficient}}\\[6pt]
&\quad+
\underbrace{
\Big(
\nabla f(b)\cdot r_g(u)
+r_f(v(u))
\Big)
}_{=:r_\varphi(u)}.
\end{aligned}
$$

Thus, defining the combined remainder by

$$
r_\varphi(u)
:=
\nabla f(b)\cdot r_g(u)
+r_f(v(u)),
$$

we can write

$$
\boxed{
\varphi(a+u)
=
\varphi(a)
+
u\big(\nabla f(b)\cdot g'(a)\big)
+
r_\varphi(u).
}
$$

By Step 3, both remainder terms satisfy

$$
\lim_{u\to0}
\frac{|\nabla f(b)\cdot r_g(u)|}{|u|}=0,
$$

and

$$
\lim_{u\to0}
\frac{|r_f(v(u))|}{|u|}=0.
$$

Therefore, by the triangle inequality,

$$
\begin{aligned}
0
&\leq
\frac{|r_\varphi(u)|}{|u|}\\
&\leq
\frac{|\nabla f(b)\cdot r_g(u)|}{|u|}
+
\frac{|r_f(v(u))|}{|u|}
\longrightarrow 0.
\end{aligned}
$$

Hence,

$$
\boxed{
\lim_{u\to0}
\frac{|r_\varphi(u)|}{|u|}=0.
}
$$

This is precisely the remainder characterization of
differentiability. Consequently, $\varphi$ is differentiable
at $a$, and its derivative is the coefficient of $u$:

$$
\boxed{
(f\circ g)'(a)
=
\varphi'(a)
=
\nabla f(g(a))\cdot g'(a).
}
$$
""")


    st.markdown("This completes the proof.")

# ==========================================
# 3. CHAIN RULE II
# ==========================================

st.divider()
st.header("3. Chain Rule II — Several Independent Variables")
st.markdown("**Theorem 2.29 (Folland).**")

st.markdown(
    "Let $g=(g_1,\\ldots,g_n):V\\subseteq\\mathbb{R}^m\\to U$ "
    "and $f:U\\subseteq\\mathbb{R}^n\\to\\mathbb{R}$, where "
    "$U$ and $V$ are open. Suppose $g$ is differentiable at $a\\in V$ "
    "and $f$ is differentiable at $b=g(a)$. Then "
    "$\\varphi=f\\circ g$ is differentiable at $a$, and"
)
st.latex(
    r"\boxed{\frac{\partial\varphi}{\partial t_k}(a)="
    r"\sum_{j=1}^{n}"
    r"\frac{\partial f}{\partial x_j}(g(a))"
    r"\frac{\partial g_j}{\partial t_k}(a)}"
)
st.markdown(
    "Here $t_1,\\ldots,t_m$ are the independent variables, "
    "and $g_1,\\ldots,g_n$ are the intermediate variables. "
    "Differentiability of the component functions $g_j$ at $a$ "
    "is equivalent to differentiability of the vector-valued map $g$ there."
)
    
with st.expander("Proof — Chain Rule II", expanded=False):

    st.markdown(r"""
**Proof.**

Let

$$
g:\mathbb{R}^m\to\mathbb{R}^n,
\qquad
f:\mathbb{R}^n\to\mathbb{R},
$$

and suppose that $g$ is differentiable at $a$ and
$f$ is differentiable at $b=g(a)$.

Define

$$
\varphi=f\circ g.
$$

We want to prove that

$$
\boxed{
\nabla\varphi(a)
=
J_g(a)^T\nabla f(g(a)).
}
$$

---

**Step 1. Differentiability expansions.**

Since $g$ is differentiable at $a$, we have

$$
g(a+h)=b+J_g(a)h+r_g(h),
$$

where

$$
\lim_{h\to0}
\frac{\|r_g(h)\|}{\|h\|}=0.
$$

Similarly, since $f$ is differentiable at $b$,

$$
f(b+v)=f(b)+\nabla f(b)\cdot v+r_f(v),
$$

where

$$
\lim_{v\to0}
\frac{|r_f(v)|}{\|v\|}=0.
$$

---

**Step 2. Substitute the inner increment.**

By the definition of composition,

$$
\begin{aligned}
\varphi(a+h)-\varphi(a)
&=f(g(a+h))-f(g(a))\\
&=f(g(a+h))-f(b).
\end{aligned}
$$

To apply the differentiability expansion of $f$,
we need to express $g(a+h)$ in the form $b+v$.

Thus, define

$$
\begin{aligned}
v(h)
&:=g(a+h)-b\\
&=J_g(a)h+r_g(h).
\end{aligned}
$$

Since $g(a+h)=b+v(h)$, we obtain

$$
\begin{aligned}
\varphi(a+h)-\varphi(a)
&=f(b+v(h))-f(b)\\[4pt]
&=\nabla f(b)\cdot v(h)+r_f(v(h))\\[4pt]
&=\nabla f(b)\cdot
\big(J_g(a)h+r_g(h)\big)+r_f(v(h))\\[4pt]
&=\nabla f(b)\cdot J_g(a)h\\
&\quad+\nabla f(b)\cdot r_g(h)
+r_f(v(h)).
\end{aligned}
$$

The first term is linear in $h$. The remaining
terms will form the combined remainder.

---

**Step 3. Show that both remainder terms are negligible.**

**First remainder term.**

By the Cauchy–Schwarz inequality,

$$
\frac{|\nabla f(b)\cdot r_g(h)|}{\|h\|}
\leq
\|\nabla f(b)\|
\frac{\|r_g(h)\|}{\|h\|}
\longrightarrow 0.
$$

This follows directly from the differentiability of $g$.

**Second remainder term.**

We want to show that

$$
\lim_{h\to0}
\frac{|r_f(v(h))|}{\|h\|}=0.
$$

Whenever $v(h)\neq0$, rewrite the expression as

$$
\boxed{
\frac{|r_f(v(h))|}{\|h\|}
=
\underbrace{
\frac{|r_f(v(h))|}{\|v(h)\|}
}_{\text{Term 1}}
\cdot
\underbrace{
\frac{\|v(h)\|}{\|h\|}
}_{\text{Term 2}}.
}
$$

We examine the two factors separately.

**Term 1.**

The differentiability of $f$ guarantees that

$$
\lim_{v\to0}
\frac{|r_f(v)|}{\|v\|}=0.
$$

Furthermore,

$$
v(h)=J_g(a)h+r_g(h).
$$

Since $J_g(a)$ is a fixed matrix, $J_g(a)h\to0$
as $h\to0$. Also, the remainder condition for $g$
implies $r_g(h)\to0$.

Therefore,

$$
v(h)\longrightarrow0.
$$

Consequently,

$$
\boxed{
\frac{|r_f(v(h))|}{\|v(h)\|}
\longrightarrow0
}
$$

whenever $v(h)\neq0$.

**Term 2.**

Using the triangle inequality,

$$
\begin{aligned}
\|v(h)\|
&=\|J_g(a)h+r_g(h)\|\\
&\leq
\|J_g(a)h\|+\|r_g(h)\|.
\end{aligned}
$$

Since $J_g(a)$ is a matrix, there exists a
constant $M\geq0$ such that

$$
\|J_g(a)h\|\leq M\|h\|
$$

for every $h\in\mathbb{R}^m$.
For example, we may take $M=\|J_g(a)\|$,
the operator norm of the matrix.

Dividing by $\|h\|$ gives

$$
\frac{\|v(h)\|}{\|h\|}
\leq
M+\frac{\|r_g(h)\|}{\|h\|}.
$$

Now recall that

$$
\lim_{h\to0}
\frac{\|r_g(h)\|}{\|h\|}=0.
$$

Choosing $\varepsilon=1$ in the definition
of this limit, there exists $\delta>0$ such that

$$
0<\|h\|<\delta
\quad\Longrightarrow\quad
\frac{\|r_g(h)\|}{\|h\|}<1.
$$

Hence, for all sufficiently small nonzero $h$,

$$
\boxed{
\frac{\|v(h)\|}{\|h\|}
\leq M+1.
}
$$

Thus, the second factor is bounded.

**Conclusion.**

Combining the two factors,

$$
\frac{|r_f(v(h))|}{\|h\|}
=
\underbrace{
\frac{|r_f(v(h))|}{\|v(h)\|}
}_{\longrightarrow0}
\cdot
\underbrace{
\frac{\|v(h)\|}{\|h\|}
}_{\text{bounded}}
\longrightarrow0.
$$

If $v(h)=0$, then $r_f(v(h))=r_f(0)=0$,
so the original expression is zero.

Therefore,

$$
\boxed{
\lim_{h\to0}
\frac{|r_f(v(h))|}{\|h\|}=0.
}
$$

---

**Step 4. Identify the gradient.**

From Step 2, we obtained

$$
\begin{aligned}
\varphi(a+h)-\varphi(a)
&=
\underbrace{
\nabla f(b)\cdot J_g(a)h
}_{\text{Linear term}}\\[6pt]
&\quad+
\underbrace{
\Big(
\nabla f(b)\cdot r_g(h)
+r_f(v(h))
\Big)
}_{=:r_\varphi(h)}.
\end{aligned}
$$

Define the combined remainder by

$$
r_\varphi(h)
:=
\nabla f(b)\cdot r_g(h)
+r_f(v(h)).
$$

By Step 3 and the triangle inequality,

$$
\begin{aligned}
0
&\leq
\frac{|r_\varphi(h)|}{\|h\|}\\
&\leq
\frac{|\nabla f(b)\cdot r_g(h)|}{\|h\|}
+
\frac{|r_f(v(h))|}{\|h\|}
\longrightarrow0.
\end{aligned}
$$

Thus,

$$
\boxed{
\lim_{h\to0}
\frac{|r_\varphi(h)|}{\|h\|}=0.
}
$$

Now observe that

$$
\nabla f(b)\cdot J_g(a)h
=
\big(J_g(a)^T\nabla f(b)\big)\cdot h.
$$

Therefore, our expansion becomes

$$
\boxed{
\varphi(a+h)
=
\varphi(a)
+
\underbrace{
\big(J_g(a)^T\nabla f(b)\big)\cdot h
}_{\text{Linear approximation}}
+
r_\varphi(h).
}
$$

This is precisely the remainder characterization
of differentiability for a scalar-valued function.

Hence, $\varphi$ is differentiable at $a$,
and its gradient is

$$
\boxed{
\nabla(f\circ g)(a)
=
J_g(a)^T\nabla f(g(a)).
}
$$

Equivalently, for each $k=1,\ldots,m$,

$$
\boxed{
\frac{\partial\varphi}{\partial t_k}(a)
=
\sum_{j=1}^{n}
\frac{\partial f}{\partial x_j}(g(a))
\frac{\partial g_j}{\partial t_k}(a).
}
$$

This completes the proof.
""")


    st.info(r"""
**The following identity:**

$$
\nabla f(b)\cdot J_g(a)h
=
\big(J_g(a)^T\nabla f(b)\big)\cdot h
$$

holds because

$$
\begin{aligned}
x\cdot(Ay)
&=x^TAy\\
&=(x^TAy)^T\\
&=y^TA^Tx\\
&=y^T(A^Tx)\\
&=y\cdot(A^Tx)\\
&=(A^Tx)\cdot y.
\end{aligned}
$$

**Here we used, in order:**

1. The definition of the dot product:
   $x\cdot y=x^Ty$.
2. The fact that a scalar equals its transpose.
3. The transpose rule for matrix products:
   $(BC)^T=C^TB^T$.
4. The associativity of matrix multiplication.
5. The definition of the dot product again.
6. The symmetry of the dot product:
   $x\cdot y=y\cdot x$.
""")






# ==========================================
# WORKED EXAMPLE — CHAIN RULE II
# ==========================================

st.header("4. Worked Example — Chain Rule II")

st.markdown(r"""
Consider the differentiable function

$$
f(x,y)=x^2+xy,
$$

and define the intermediate variables

$$
x(s,t)=s+t,
\qquad
y(s,t)=st.
$$

The resulting composite function is

$$
\boxed{
z(s,t)=f(x(s,t),y(s,t))
=(s+t)^2+(s+t)st.
}
$$

We will compute the partial derivatives of $z$
using the multivariable chain rule and then
verify the results by direct differentiation.
""")

with st.expander("Derivation — Apply the Chain Rule", expanded=False):

    st.markdown(r"""
**Step 1. Compute the derivatives of the outer function.**

Since

$$
f(x,y)=x^2+xy,
$$

we have

$$
\frac{\partial f}{\partial x}=2x+y,
\qquad
\frac{\partial f}{\partial y}=x.
$$

Therefore,

$$
\nabla f(x,y)=
\begin{pmatrix}
2x+y\\
x
\end{pmatrix}.
$$

---

**Step 2. Compute the Jacobian of the inner function.**

Let

$$
g(s,t)=
\begin{pmatrix}
x(s,t)\\
y(s,t)
\end{pmatrix}
=
\begin{pmatrix}
s+t\\
st
\end{pmatrix}.
$$

Its Jacobian matrix is

$$
J_g(s,t)=
\begin{pmatrix}
\frac{\partial x}{\partial s}
&
\frac{\partial x}{\partial t}\\
\frac{\partial y}{\partial s}
&
\frac{\partial y}{\partial t}
\end{pmatrix}
=
\begin{pmatrix}
1&1\\
t&s
\end{pmatrix}.
$$

---

**Step 3. Apply the chain rule.**

Recall that

$$
\nabla z(s,t)
=
J_g(s,t)^T\nabla f(g(s,t)).
$$

Substituting the intermediate variables,

$$
\nabla f(g(s,t))
=
\begin{pmatrix}
2(s+t)+st\\
s+t
\end{pmatrix}.
$$

Hence,

$$
\begin{aligned}
\nabla z(s,t)
&=
\begin{pmatrix}
1&t\\
1&s
\end{pmatrix}
\begin{pmatrix}
2(s+t)+st\\
s+t
\end{pmatrix}\\[6pt]
&=
\begin{pmatrix}
2(s+t)+st+t(s+t)\\
2(s+t)+st+s(s+t)
\end{pmatrix}.
\end{aligned}
$$

Therefore,

$$
\boxed{
\frac{\partial z}{\partial s}
=
2(s+t)+2st+t^2
}
$$

and

$$
\boxed{
\frac{\partial z}{\partial t}
=
2(s+t)+s^2+2st.
}
$$

---

**Step 4. Verify by direct differentiation.**

Recall that

$$
z(s,t)=(s+t)^2+(s+t)st.
$$

Expanding,

$$
z(s,t)=s^2+2st+t^2+s^2t+st^2.
$$

Differentiating directly,

$$
\frac{\partial z}{\partial s}
=
2s+2t+2st+t^2,
$$

and

$$
\frac{\partial z}{\partial t}
=
2s+2t+s^2+2st.
$$

These expressions agree with the results
obtained using the multivariable chain rule.

**Thus, both methods give the same gradient.**
""")


# ==========================================
# 5. DIRECT AND INDIRECT DEPENDENCE
# ==========================================


st.header("5. Direct and Indirect Dependence")

st.markdown(r"""
An independent variable may appear both through
intermediate variables and directly in the outer function.

For example, consider

$$
w(t)=f(x(t),y(t),t).
$$

Recall the multivariable chain rule:

$$
\boxed{
(f\circ g)'(t)=\nabla f(g(t))\cdot g'(t).
}
$$

To apply it, define the inner function by

$$
g(t)=
\begin{pmatrix}
x(t)\\
y(t)\\
t
\end{pmatrix}.
$$

Then $w=f\circ g$, and

$$
g'(t)=
\begin{pmatrix}
x'(t)\\
y'(t)\\
1
\end{pmatrix}.
$$

Applying the chain rule gives

$$
\begin{aligned}
w'(t)
&=\nabla f(g(t))\cdot g'(t)\\[6pt]
&=
\begin{pmatrix}
\frac{\partial f}{\partial x}(g(t))\\
\frac{\partial f}{\partial y}(g(t))\\
\frac{\partial f}{\partial t}(g(t))
\end{pmatrix}
\cdot
\begin{pmatrix}
x'(t)\\
y'(t)\\
1
\end{pmatrix}.
\end{aligned}
$$

Therefore,

$$
\boxed{
\frac{dw}{dt}
=
\frac{\partial f}{\partial x}x'(t)
+
\frac{\partial f}{\partial y}y'(t)
+
\frac{\partial f}{\partial t}.
}
$$

All partial derivatives of $f$ are evaluated
at $(x(t),y(t),t)$.

The direct dependence on $t$ contributes the final term,
because the derivative of the third component of $g$ is $1$.
""")


with st.expander("Example — direct and indirect dependence", expanded=False):
    st.latex(
        r"f(x,y,t)=x^2y+tx,\qquad x(t)=t^2,\quad y(t)=\sin t."
    )
    st.latex(r"w(t)=t^4\sin t+t^3.")
    st.markdown("Differentiating the expression directly gives")
    st.latex(r"w'(t)=4t^3\sin t+t^4\cos t+3t^2.")
    st.markdown("The multivariable chain rule gives the same result:")
    st.latex(
        r"\begin{aligned}"
        r"w'(t)&=f_x x'(t)+f_y y'(t)+f_t\\"
        r"&=(2xy+t)(2t)+x^2\cos t+x\\"
        r"&=4t^3\sin t+t^4\cos t+3t^2."
        r"\end{aligned}"
    )

st.divider()
st.caption(
    "Reference: G. B. Folland, Advanced Calculus, 2nd edition, "
    "§2.3, Theorems 2.26, and 2.29. "
    "The full proof of Theorem 2.29 is an additional explanation written for Math Lab."
)
