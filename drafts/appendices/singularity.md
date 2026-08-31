# Adjoint formulation for a coupled eigenvalue–source problem: singularity, normalization, gauge freedom, and response dependence

## Purpose of this note

This note collects the reasoning developed around the adjoint formulation of a coupled eigenvalue/source problem of the form encountered in coupled neutronics–thermal-hydraulics models.

The main conceptual questions are:

1. why the neutronics adjoint equation is singular;
2. how its Fredholm compatibility condition determines the multiplier associated with the direct flux normalization;
3. what is meant by the decomposition
   [
   \phi^*=\phi_p^*+\alpha\phi_h^*;
   ]
4. why the split between particular and homogeneous parts is not intrinsically unique;
5. what a “gauge” means in this context and why choosing one is legitimate;
6. how the scalar equation obtained by differentiating with respect to (k_{\mathrm{eff}}) removes the remaining indeterminacy of the **full coupled adjoint**;
7. how the picture changes when the response depends:

   * only on (k_{\mathrm{eff}});
   * only on the state variables ((\phi,T));
   * on both;
8. how all three cases are obtained continuously from one generic formulation.

The eventual goal is to turn this into a concise and rigorous subsection for a LaTeX PhD manuscript.

---

# 1. Direct problem

Let
[
k:=k_{\mathrm{eff}}.
]

Consider the coupled problem
[
A(T)\phi=\frac1kF(T)\phi,
\tag{1}
]
together with the source problem
[
BT=q(\phi,T),
\tag{2}
]
where
[
q(\phi,T):=\operatorname{pow}(\phi,T),
]
and the normalization
[
\int_\Omega q(\phi,T),dx=P.
\tag{3}
]

Introduce
[
M(T,k):=A(T)-\frac1kF(T).
]

The direct problem can therefore be written as
[
M(T,k)\phi=0,
]
[
BT-q(\phi,T)=0,
]
[
\int_\Omega q(\phi,T),dx-P=0.
]

In many applications (q) is linear in (\phi), although its coefficients may depend on (T).

---

# 2. General response and Lagrangian

Consider the general scalar response
[
J(\phi,T,k)=r(\phi,T)+g(k).
]

The three cases of interest are:

* pure eigenvalue response:
  [
  r=0,\qquad J=g(k);
  ]
* pure state-functional response:
  [
  g=0,\qquad J=r(\phi,T);
  ]
* general mixed response:
  [
  J=r(\phi,T)+g(k).
  ]

Introduce the adjoint variables
[
\phi^*,\qquad T^*,\qquad P^*,
]
where (P^*) is the scalar Lagrange multiplier associated with the normalization (3).

With the residual convention (BT-q=0), use
[
\begin{aligned}
\mathcal L
={}&r(\phi,T)+g(k)
+\langle M(T,k)\phi,\phi^*\rangle
\
&+\langle BT-q(\phi,T),T^*\rangle
+P^*
\left(
\int_\Omega q(\phi,T),dx-P
\right).
\end{aligned}
\tag{4}
]

For a pure eigenvalue response (J=j(k)), this reduces to the originally considered Lagrangian
[
\mathcal L
==========

\langle A(T)\phi,\phi^*\rangle
-\frac1k\langle F(T)\phi,\phi^*\rangle
+\langle BT,T^*\rangle
-\langle q(\phi,T),T^*\rangle
+P^*
\left(
\int_\Omega q(\phi,T),dx-P
\right)
+j(k).
]

---

# 3. General adjoint equations

## 3.1 Variation with respect to (\phi)

For every perturbation (\delta\phi),
[
\begin{aligned}
0={}&
\langle M,\delta\phi,\phi^*\rangle
-\langle q_\phi[\delta\phi],T^*\rangle
\
&+P^*\int_\Omega q_\phi[\delta\phi],dx
+r_\phi[\delta\phi].
\end{aligned}
]

Thus
[
\boxed{
\langle M^*\phi^*,\delta\phi\rangle
===================================

## \langle q_\phi[\delta\phi],T^*\rangle

## P^*\int_\Omega q_\phi[\delta\phi],dx

r_\phi[\delta\phi].
}
\tag{5}
]

Symbolically,
[
M^*\phi^*
=========

q_\phi^*(T^*-P^*)-r_\phi^*,
]
provided the notation (T^*-P^*) is understood as identifying the scalar (P^*) with a spatially constant function in the appropriate dual pairing.

For the pure eigenvalue response (r=0),
[
\boxed{
M^*\phi^*=q_\phi^*(T^*-P^*).
}
\tag{5a}
]

---

## 3.2 Variation with respect to (T)

For every perturbation (\delta T),
[
\begin{aligned}
0={}&
\langle M_T[\delta T]\phi,\phi^*\rangle
+\langle B\delta T,T^*\rangle
\
&-\langle q_T[\delta T],T^*\rangle
+P^*\int_\Omega q_T[\delta T],dx
+r_T[\delta T].
\end{aligned}
]

Hence
[
\boxed{
\begin{aligned}
\langle B^*T^*,\delta T\rangle
={}&
-\langle M_T[\delta T]\phi,\phi^*\rangle
\
&+\langle q_T[\delta T],T^*\rangle
-P^*\int_\Omega q_T[\delta T],dx
-r_T[\delta T].
\end{aligned}
}
\tag{6}
]

Equivalently,
[
B^*T^*
======

-(M_T\phi)^*\phi^*
+q_T^*(T^*-P^*)
-r_T^*.
]

**Important sign convention:** with the Lagrangian (4), based on the direct residual (BT-q=0), the (q_T) contribution appears with the sign shown above. If the thermal residual is instead defined as (q-BT=0), the corresponding signs change.

---

## 3.3 Variation with respect to (k)

Since
[
M(T,k)=A(T)-\frac1kF(T),
]
one has
[
M_k\phi=\frac1{k^2}F(T)\phi.
]

Therefore
[
\boxed{
\frac1{k^2}\langle F(T)\phi,\phi^*\rangle+g'(k)=0.
}
\tag{7}
]

For
[
g(k)=1-\frac1k,
]
[
g'(k)=\frac1{k^2},
]
and therefore
[
\boxed{
\langle F(T)\phi,\phi^*\rangle=-1.
}
\tag{7a}
]

This equation is sometimes described informally as the “normalization of the adjoint”. A more precise interpretation is developed below.

---

# 4. Singularity of the neutronics adjoint

Because the direct eigenproblem satisfies
[
M\phi=0,
]
(M) is singular.

Assuming a simple eigenpair,
[
\ker M=\operatorname{span}{\phi}.
]

Similarly,
[
\ker M^*
========

\operatorname{span}{\psi},
]
where (\psi) is the usual homogeneous adjoint neutronic eigenvector:
[
M^*\psi=0.
]

Equation (5) therefore has a solution only if its right-hand side is orthogonal to (\ker M).

Applying the Fredholm alternative gives
[
\boxed{
\langle q_\phi[\phi],T^*\rangle
-------------------------------

## P^*\int_\Omega q_\phi[\phi],dx

r_\phi[\phi]
=0.
}
\tag{8}
]

If (q) is linear in (\phi), then
[
q_\phi[\phi]=q(\phi,T).
]

Using the direct normalization
[
\int_\Omega q(\phi,T),dx=P,
]
one obtains
[
\boxed{
P^*
===

\frac{
\displaystyle
\int_\Omega T^*q(\phi,T),dx-r_\phi[\phi]
}{P}.
}
\tag{9}
]

For a pure eigenvalue response (r=0),
[
\boxed{
P^*
===

\frac1P
\int_\Omega T^*q(\phi,T),dx.
}
\tag{9a}
]

Equation (8) is a **solvability condition**, not an adjoint normalization.

---

# 5. The local neutronics decomposition

For fixed (T^*) and (P^*), equation (5) has the form
[
M^*\phi^*=s.
]

Once the compatibility condition is satisfied, its general solution is
[
\boxed{
\phi^*=\phi_p^*+\alpha\psi,
}
\tag{10}
]
where
[
M^*\phi_p^*=s,
\qquad
M^*\psi=0.
]

This is the standard “particular plus homogeneous” decomposition.

However, two separate issues must not be confused.

First, (\phi_p^*) is not unique:
[
\phi_p^*+\beta\psi
]
is also a particular solution for any (\beta).

Second, in the coupled problem, (T^*) and (P^*) are themselves unknown and are coupled to (\phi^*) through (6) and (8).

Therefore the coefficient (\alpha) in (10) is **not an independent free parameter of the full coupled adjoint**.

Adding (\alpha\psi) to (\phi^*) while keeping (T^*) and (P^*) fixed generally violates the thermal adjoint equation.

This is an important distinction.

---

# 6. Why “how much of (\phi^*) is homogeneous?” has no intrinsic answer

Suppose
[
\phi^*=\phi_p^*+\alpha\psi.
]

For any scalar (\beta), define
[
\widetilde{\phi}_p^*
====================

\phi_p^*+\beta\psi.
]

Then
[
M^*\widetilde{\phi}_p^*
=======================

M^*\phi_p^*
]
and
[
\phi^*
======

\widetilde{\phi}_p^*
+
(\alpha-\beta)\psi.
]

Hence the pairs
[
(\phi_p^*,\alpha)
]
and
[
(\phi_p^*+\beta\psi,\alpha-\beta)
]
represent exactly the same total adjoint (\phi^*).

Consequently, the question

> “How much of (\phi^*) is (\phi_p^*), and how much is (\psi)?”

has no unique answer until a convention is chosen for what is meant by “the particular solution”.

The total (\phi^*) may be unique; its decomposition is not.

---

# 7. Meaning of a gauge choice

The word “gauge” refers precisely to this redundant representation.

The equation
[
M^*\phi_p^*=s
]
determines not one particular solution but an equivalence class
[
[\phi_p^*]
\in
X/\ker M^*.
]

A gauge is simply a rule that selects one representative of this equivalence class.

For example, one may impose
[
\langle F\phi,\phi_p^*\rangle=0.
\tag{11}
]

Provided
[
\langle F\phi,\psi\rangle\neq0,
]
every equivalence class has exactly one representative satisfying (11).

Indeed, starting from any particular solution (\widetilde\phi_p^*), define
[
\phi_p^*
========

## \widetilde\phi_p^*

\frac{
\langle F\phi,\widetilde\phi_p^*\rangle
}{
\langle F\phi,\psi\rangle
}
\psi.
]

Then
[
M^*\phi_p^*=s
]
and
[
\langle F\phi,\phi_p^*\rangle=0.
]

Thus imposing a gauge does **not** modify the physical adjoint. It only gives a unique coordinate representation of it.

This is analogous to choosing a complement
[
X=X_c\oplus\ker M^*.
]

The equation determines the equivalence class modulo the kernel; the gauge chooses a representative in (X_c).

---

# 8. The more rigorous object: the full coupled adjoint null mode

The previous discussion based only on (M^*) is useful, but the cleanest algebra involves the entire coupled adjoint system.

Let
[
\lambda
:=
\begin{pmatrix}
\phi^*\
T^*\
P^*
\end{pmatrix}.
]

The Jacobian of the direct system with respect to
[
x=(\phi,T,k)
]
can be represented schematically as
[
\mathcal J
==========

\begin{pmatrix}
M & K_T & f_k\
-q_\phi & B-q_T & 0\
n_\phi & n_T & 0
\end{pmatrix},
\tag{12}
]
where
[
K_T[\delta T]=M_T[\delta T]\phi,
]
[
f_k=\frac1{k^2}F\phi,
]
and
[
n_\phi[\delta\phi]
==================

\int_\Omega q_\phi[\delta\phi],dx,
\qquad
n_T[\delta T]
=============

\int_\Omega q_T[\delta T],dx.
]

The full adjoint equation is simply
[
\boxed{
\mathcal J^*\lambda
===================

*

\begin{pmatrix}
r_\phi\
r_T\
g'(k)
\end{pmatrix}.
}
\tag{13}
]

Assuming the normalized direct problem is locally well posed, (\mathcal J) is nonsingular, and therefore the **full adjoint is unique**.

This is fundamental:

> The physical adjoint is not gauge-indeterminate once the full augmented adjoint system is imposed.

The apparent indeterminacy appears when the (k)-stationarity equation is temporarily removed.

---

# 9. Truncated adjoint system and its one-dimensional nullspace

Separate (13) into

[
\mathcal H\lambda
=================

*

\begin{pmatrix}
r_\phi\
r_T
\end{pmatrix},
\tag{14}
]
containing the (\phi)- and (T)-stationarity equations, and

[
c(\lambda)+g'(k)=0,
\tag{15}
]
where
[
\boxed{
c(\lambda)
:=
\frac1{k^2}
\langle F\phi,\phi^*\rangle.
}
\tag{16}
]

The operator (\mathcal H) has one fewer scalar equation than unknowns.

Under the usual simple-eigenpair regularity assumptions,
[
\dim\ker\mathcal H=1.
]

Let
[
h=
\begin{pmatrix}
\phi_h^*\
T_h^*\
P_h^*
\end{pmatrix}
]
span this nullspace:
[
\mathcal Hh=0.
\tag{17}
]

**Important:** in general,
[
\phi_h^*
]
is **not necessarily the same object** as the uncoupled neutronic adjoint eigenvector
[
\psi\in\ker M^*.
]

Indeed, the first row of
[
\mathcal Hh=0
]
generally reads
[
M^*\phi_h^*
===========

q_\phi^*(T_h^*-P_h^*),
]
which need not vanish.

Therefore:

* (\psi) is the null vector of the isolated neutronics operator (M^*);
* (h) is the null vector of the **full truncated coupled adjoint system**.

The latter is the correct object for discussing the one remaining freedom of the coupled adjoint.

---

# 10. General algebra of the remaining freedom

Suppose
[
\lambda_p
]
is one particular solution of
[
\mathcal H\lambda_p
===================

*

\begin{pmatrix}
r_\phi\
r_T
\end{pmatrix}.
]

Then every solution of the truncated adjoint system is
[
\boxed{
\lambda=\lambda_p+\alpha h.
}
\tag{18}
]

Equation (15) gives
[
c(\lambda_p)+\alpha c(h)+g'(k)=0.
]

Hence
[
\boxed{
\alpha
======

-\frac{
g'(k)+c(\lambda_p)
}{
c(h)
}.
}
\tag{19}
]

Equivalently,
[
\boxed{
\alpha
======

\frac{
-k^2g'(k)
-\langle F\phi,\phi_p^*\rangle
}{
\langle F\phi,\phi_h^*\rangle
}.
}
\tag{20}
]

This is the precise algebraic statement of how the (k)-stationarity equation removes the remaining one-dimensional freedom.

For regularity, one needs
[
c(h)\neq0.
]

If (c(h)=0), the scalar equation could not remove the nullspace and the full augmented Jacobian would remain singular.

---

# 11. A particularly useful gauge

Because (\lambda_p) itself is only defined modulo (h), one may choose the representative satisfying
[
\boxed{
c(\lambda_p)=0.
}
\tag{21}
]

In terms of the neutronics component,
[
\langle F\phi,\phi_p^*\rangle=0.
]

This is a natural choice because the same functional (c) occurs in the missing scalar (k)-equation.

With this gauge,
[
\boxed{
\alpha=-\frac{g'(k)}{c(h)}
}
\tag{22}
]
or
[
\boxed{
\alpha
======

-\frac{
k^2g'(k)
}{
\langle F\phi,\phi_h^*\rangle
}.
}
\tag{23}
]

One may additionally normalize (h) itself by
[
c(h)=1,
\tag{24}
]
in which case
[
\boxed{
\alpha=-g'(k).
}
\tag{25}
]

Alternatively, one may normalize its neutronics component by
[
\langle F\phi,\phi_h^*\rangle=1,
]
giving
[
\alpha=-k^2g'(k).
]

These are only coordinate conventions; the final adjoint is unchanged.

---

# 12. Three response cases

## 12.1 Case I: response depends only on the eigenvalue

Let
[
J=g(k).
]

Then
[
r_\phi=r_T=0.
]

The truncated system is homogeneous:
[
\mathcal H\lambda=0.
]

Therefore
[
\boxed{
\lambda=\alpha h.
}
\tag{26}
]

The (k)-equation gives
[
\alpha c(h)+g'(k)=0,
]
hence
[
\boxed{
\alpha=-\frac{g'(k)}{c(h)}.
}
\tag{27}
]

For
[
g(k)=1-\frac1k,
]
[
g'(k)=\frac1{k^2},
]
and the physical adjoint satisfies
[
\boxed{
\langle F\phi,\phi^*\rangle=-1.
}
\tag{28}
]

In this special case, the scalar (k)-equation really does act like an adjoint normalization: the state-adjoint subsystem is homogeneous and determines only a direction, while (7) determines its amplitude.

However, the direction involved is rigorously the full coupled null mode (h), not necessarily the isolated neutronic eigenvector (\psi).

---

## 12.2 Case II: response depends only on the state variables

Let
[
J=r(\phi,T).
]

Then
[
g'(k)=0.
]

The truncated adjoint is inhomogeneous:
[
\mathcal H\lambda
=================

*

\begin{pmatrix}
r_\phi\
r_T
\end{pmatrix}.
]

Choose any particular solution (\lambda_p). Then
[
\lambda=\lambda_p+\alpha h.
]

The (k)-equation becomes
[
c(\lambda)=0.
]

Therefore
[
\boxed{
\alpha
======

-\frac{c(\lambda_p)}{c(h)}.
}
\tag{29}
]

So even in this case the scalar (k)-equation is essential: it selects one member of the affine family generated by the truncated system.

If the particular solution is **defined** using the gauge
[
c(\lambda_p)=0,
]
then
[
\boxed{
\alpha=0.
}
]

But this does **not** mean that the physical adjoint somehow contains “no homogeneous component” in an invariant sense.

It simply means that the particular representative was chosen to coincide with the unique full adjoint.

Under another gauge, the same physical adjoint would be represented by a nonzero (\alpha).

Therefore the “amount of homogeneous mode” is gauge-dependent.

---

## 12.3 Case III: response depends on both

Let
[
J=r(\phi,T)+g(k).
]

Then
[
\mathcal H\lambda
=================

*

\begin{pmatrix}
r_\phi\
r_T
\end{pmatrix},
]
and
[
c(\lambda)=-g'(k).
]

For any particular solution (\lambda_p),
[
\lambda=\lambda_p+\alpha h,
]
with
[
\boxed{
\alpha
======

-\frac{
g'(k)+c(\lambda_p)
}{
c(h)
}.
}
\tag{30}
]

If the particular solution is chosen in the gauge
[
c(\lambda_p)=0,
]
then
[
\boxed{
\alpha=-\frac{g'(k)}{c(h)}.
}
\tag{31}
]

In this gauge, the state-dependent part of the response determines the particular adjoint and the eigenvalue-dependent part determines the additional component along (h).

This separation is convenient, but it is a consequence of the chosen decomposition rather than an invariant physical partition of the adjoint.

---

# 13. Continuous interpolation between the three cases

The cleanest way to understand the three cases is to introduce
[
\boxed{
J_{\eta,\mu}
============

\eta,r(\phi,T)+\mu,g(k),
}
\tag{32}
]
with
[
\eta,\mu\in\mathbb R.
]

Then

* pure eigenvalue response:
  [
  (\eta,\mu)=(0,1);
  ]
* pure state response:
  [
  (\eta,\mu)=(1,0);
  ]
* generic mixed response:
  [
  (\eta,\mu)=(1,1).
  ]

The adjoint equations become
[
\mathcal H\lambda_{\eta,\mu}
============================

-\eta
\begin{pmatrix}
r_\phi\
r_T
\end{pmatrix},
\tag{33}
]
and
[
c(\lambda_{\eta,\mu})
=====================

-\mu g'(k).
\tag{34}
]

There is no singular transition between the three cases.

The full adjoint depends linearly and continuously on ((\eta,\mu)).

---

# 14. The cleanest continuous decomposition

Define (\lambda_r) as the unique adjoint associated with the pure state response:
[
\mathcal H\lambda_r
===================

*

\begin{pmatrix}
r_\phi\
r_T
\end{pmatrix},
\qquad
c(\lambda_r)=0.
\tag{35}
]

Define (h) by
[
\mathcal Hh=0.
]

Normalize (h), for example, by
[
c(h)=1.
\tag{36}
]

Then the pure eigenvalue adjoint is
[
\lambda_g=-g'(k)h.
\tag{37}
]

The adjoint for the general response is simply
[
\boxed{
\lambda_{\eta,\mu}
==================

## \eta,\lambda_r

\mu,g'(k)h.
}
\tag{38}
]

Equivalently,
[
\boxed{
\lambda_{\eta,\mu}
==================

\eta,\lambda_r
+
\mu,\lambda_g.
}
\tag{39}
]

This follows directly from the linearity of the adjoint problem with respect to the derivative of the scalar response.

This is probably the clearest conceptual picture.

There is a continuous transition:

### Mixed (\rightarrow) pure state response

Let
[
\mu\to0.
]

Then
[
\lambda_{\eta,\mu}\to\eta\lambda_r.
]

The contribution associated with the eigenvalue derivative disappears continuously.

### Mixed (\rightarrow) pure eigenvalue response

Let
[
\eta\to0.
]

Then
[
\lambda_{\eta,\mu}\to-\mu g'(k)h.
]

The inhomogeneous state-response forcing disappears continuously, leaving only the homogeneous direction of the truncated coupled adjoint, whose amplitude is fixed by the (k)-equation.

---

# 15. Why the gauge still does not change the physics

Suppose another particular solution is chosen:
[
\widetilde\lambda_r
===================

\lambda_r+\beta h.
]

Then its coefficient in the decomposition changes correspondingly:
[
\widetilde\alpha
================

\alpha-\eta\beta.
]

But
[
\eta\widetilde\lambda_r+\widetilde\alpha h
==========================================

\eta\lambda_r+\alpha h.
]

Hence the total adjoint is invariant.

The gauge changes only the coordinates
[
(\lambda_p,\alpha),
]
not
[
\lambda.
]

This is the precise reason one is “allowed” to choose a gauge.

---

# 16. Geometric interpretation

For the isolated singular equation
[
M^*\phi^*=s,
]
the set of solutions is an affine line
[
\phi_p^*+\operatorname{span}{\psi}.
]

There is no distinguished origin on that affine line.

Choosing a particular solution is equivalent to choosing an origin.

The coefficient (\alpha) only has meaning relative to that choice.

For the full coupled truncated adjoint,
[
\mathcal H\lambda=b,
]
the same geometry holds:
[
\lambda_p+\operatorname{span}{h}.
]

The missing (k)-stationarity equation intersects this affine line at one point.

That intersection is the unique physical adjoint.

Thus the most useful geometric picture is:

1. the ((\phi,T))-adjoint equations define an affine one-dimensional family;
2. the (k)-adjoint equation selects one point on that family.

For a pure eigenvalue response, the affine family passes through the origin:
[
\operatorname{span}{h}.
]

For a state response, it is a translated line:
[
\lambda_p+\operatorname{span}{h}.
]

The mixed case is the same translated line but intersected with a different scalar hyperplane.

---

# 17. Terminology recommended for the thesis

It may be slightly misleading to say simply

> “Equation (7) normalizes the adjoint.”

That statement is exactly accurate only in the pure-eigenvalue-response case, where the truncated adjoint system is homogeneous.

A more general and precise statement is:

> Because the stationarity equations associated with the state variables contain one fewer scalar equation than adjoint unknowns, they determine the adjoint only up to a one-dimensional null direction. The stationarity condition associated with the eigenvalue removes this remaining indeterminacy. For a response depending only on the eigenvalue, this condition reduces to a normalization of the homogeneous adjoint solution.

Another possible formulation:

> The singularity of the neutronic eigenvalue operator should be distinguished from the one-dimensional indeterminacy of the coupled adjoint subsystem obtained before imposing stationarity with respect to (k_{\mathrm{eff}}). The former requires a Fredholm compatibility condition, whereas the latter is removed by the (k_{\mathrm{eff}})-stationarity equation.

This distinction is important.

---

# 18. Points that should be kept distinct in the manuscript

## A. Fredholm compatibility versus normalization

The condition
[
\langle \text{RHS of }M^*\phi^*=\cdots,\phi\rangle=0
]
is a solvability condition.

It determines (P^*) relative to the other adjoint variables.

It does not fix the amplitude of the adjoint.

---

## B. Neutronics nullspace versus coupled-adjoint nullspace

The isolated neutronics operator has
[
\ker M^*=\operatorname{span}{\psi}.
]

The truncated **coupled** adjoint has
[
\ker\mathcal H=\operatorname{span}{h}.
]

These should not automatically be identified.

The neutronics component of (h) need not itself satisfy
[
M^*\phi_h^*=0.
]

---

## C. Physical adjoint versus decomposition

The physical full adjoint
[
(\phi^*,T^*,P^*)
]
is unique under the usual regularity assumptions.

The decomposition
[
\phi^*=\phi_p^*+\alpha\psi
]
is not unique.

A gauge fixes the decomposition, not the physics.

---

## D. Pure eigenvalue response is a special case

For
[
J=g(k),
]
the truncated coupled adjoint system is homogeneous.

Therefore its solution is genuinely a direction plus a scale, and equation (7) fixes that scale.

This is why the language of “adjoint normalization” feels especially natural in this case.

---

## E. Pure state response is not homogeneous

For
[
J=r(\phi,T),
]
the state derivatives (r_\phi,r_T) force the adjoint system.

Equation (7) becomes
[
\langle F\phi,\phi^*\rangle=0.
]

It is still essential for uniqueness, but is better interpreted as a scalar side condition than as a normalization to a nonzero amplitude.

---

# 19. Suggested compact derivation for eventual manuscript use

A possible manuscript route is:

1. define the augmented direct residual
   [
   R(\phi,T,k)=0;
   ]

2. state that the normalization condition removes the scale invariance of the direct eigenvector so that the augmented Jacobian is nonsingular for a simple eigenpair;

3. introduce
   [
   J=r(\phi,T)+g(k)
   ]
   and the Lagrangian;

4. derive the three adjoint stationarity equations;

5. note that the neutronics adjoint operator (M^*) is singular and derive its Fredholm compatibility condition, giving (P^*);

6. explain that the (\phi)- and (T)-stationarity equations alone leave a one-dimensional family
   [
   \lambda_p+\alpha h;
   ]

7. show that the (k)-stationarity equation gives
   [
   \alpha
   ======

   -\frac{g'(k)+c(\lambda_p)}{c(h)};
   ]

8. optionally choose
   [
   c(\lambda_p)=0
   ]
   to obtain a convenient decomposition;

9. explain the three response cases and, if useful, introduce
   [
   J_{\eta,\mu}
   ============

   \eta r+\mu g
   ]
   to show that the transitions are continuous.

---

# 20. Especially useful result for the response (1-1/k)

For
[
J(k)=1-\frac1k,
]
one has
[
J'(k)=\frac1{k^2}.
]

The (k)-stationarity equation therefore gives
[
\frac1{k^2}
\langle F\phi,\phi^*\rangle
+
\frac1{k^2}
=0,
]
hence
[
\boxed{
\langle F\phi,\phi^*\rangle=-1.
}
]

For this pure eigenvalue response, if (h) spans the nullspace of the truncated coupled adjoint system, then
[
\lambda=\alpha h,
]
and
[
\alpha
======

-\frac1{\langle F\phi,\phi_h^*\rangle}
]
if the (k^{-2}) factors are cancelled as above.

If (h) is itself normalized such that
[
\langle F\phi,\phi_h^*\rangle=1,
]
then simply
[
\alpha=-1.
]

---

# 21. Questions Codex should examine before producing final thesis text

1. Check the exact sign convention used elsewhere in the thesis for:

   * the thermal residual;
   * the Lagrangian;
   * the definition of (P^*).

2. Determine whether
   [
   q=\operatorname{pow}
   ]
   is strictly linear in (\phi) in the actual model. Equation (9) assumes
   [
   q_\phi[\phi]=q.
   ]

3. Determine whether (q) depends explicitly on (T). If not,
   [
   q_T=0
   ]
   and the thermal adjoint simplifies.

4. Translate all abstract duality pairings into the notation already used in the thesis.

5. Decide whether it is worth introducing the full augmented Jacobian (\mathcal J). It is conceptually the cleanest explanation, but may be more algebra than needed in the final manuscript.

6. Avoid implying that the homogeneous component of the coupled adjoint is necessarily the ordinary isolated neutronics adjoint eigenvector.

7. Avoid saying that a gauge changes the adjoint solution. It only changes its particular/homogeneous representation.

8. Consider using the phrase **one-dimensional indeterminacy** rather than “normalization freedom” in the generic response case.

9. Reserve the phrase **adjoint normalization** mainly for the pure eigenvalue-response case.

---

# 22. Core conceptual summary

The entire discussion can be compressed into the following statements.

The direct eigenproblem makes the neutronics operator singular. Consequently, the neutronics adjoint equation requires a Fredholm compatibility condition. This condition determines the multiplier associated with the direct power normalization.

Once compatibility is satisfied, the isolated neutronics adjoint admits a particular-plus-nullspace representation, but that representation is not unique. In the coupled problem, moreover, the coefficient of the isolated neutronics null vector cannot be varied independently because the thermal adjoint equation couples (\phi^*), (T^*), and (P^*).

The correct global picture is obtained by considering the adjoint equations associated with ((\phi,T)) as a truncated coupled system. Under the usual regularity assumptions, this system has a one-dimensional nullspace. Its solutions therefore form an affine line
[
\lambda_p+\alpha h.
]

The stationarity equation associated with (k) selects one point on this line:
[
\alpha
======

-\frac{g'(k)+c(\lambda_p)}{c(h)}.
]

For a pure eigenvalue response, the affine line passes through the origin and the (k)-equation acts as a genuine normalization of the homogeneous coupled adjoint.

For a pure state response, the line is translated by the state-response forcing, and the (k)-equation imposes
[
c(\lambda)=0.
]

For a mixed response, both effects coexist.

Finally, the response
[
J_{\eta,\mu}
============

\eta r(\phi,T)+\mu g(k)
]
provides a continuous interpolation between all three cases, and by linearity of the adjoint equation one may write, after a convenient choice of representative,
[
\lambda_{\eta,\mu}
==================

\eta\lambda_r+\mu\lambda_g.
]

There is therefore no discontinuity between the three situations. The apparent obscurity comes primarily from conflating the unique physical adjoint with a non-unique decomposition of that adjoint into particular and homogeneous components.
