# Population, decay, cooling and orthogonal trajectories

> Theme: Ordinary Differential Equations · Population, decay, cooling and orthogonal trajectories

## Four classical applications

Modelling with first-order equations follows a fixed script: state "rate of change = net inflow − net outflow", translate each phrase into $y$ and its derivatives, then solve and use the initial value to fix constants. L49 covers four model types.

## 1. Unrestricted population / epidemic growth

Let $y(t)$ be the number at time $t$, with constant difference $k$ between birth and death rates; then $\frac{dy}{dt}=ky$, solution $y=y_0e^{kt}$.

**Ex 3.1.10** An infectious disease: initially $10000$ people; after one year $80\%$ remain uninfected, and the rate of change is proportional to the number of uninfected. Let $y(t)$ be the number uninfected after $t$ years; $y'=-ky$ ($k$ to be determined).

- $y(1)=0.8y_0\Rightarrow e^{-k}=0.8\Rightarrow k=-\ln0.8\approx0.2231$;
- when does it drop to $1000$? $1000=10000e^{-kt}\Rightarrow t=\dfrac{\ln10}{k}\approx\dfrac{2.3026}{0.2231}\approx10.3$ years.

## 2. Radioactive decay and half-life

The decay rate is proportional to the number of atoms present: $y'=-ky$, $y=y_0e^{-kt}$. The half-life $T$ satisfies $\frac{y_0}{2}=y_0e^{-kT}$, hence

$$T=\frac{\ln2}{k},\qquad k=\frac{\ln2}{T}.$$

This is the standard move "given the half-life, determine $k$", and the principle of carbon-14 dating. Note $k>0$ (decay), the opposite sign convention from the growth model.

## 3. Newton's law of cooling

The rate of change of the difference between the body temperature $H(t)$ and the ambient temperature $H_S$ is proportional to that difference:

$$\frac{dH}{dt}=-k(H-H_S)\quad\Longleftrightarrow\quad \frac{dy}{dt}=-ky,\quad y=H-H_S .$$

Hence $H(t)=H_S+(H_0-H_S)e^{-kt}$: the body temperature approaches the ambient temperature exponentially.

**Ex 3.1.12** A hard-boiled egg at $98\,^\circ\mathrm C$ is placed in water at $18\,^\circ\mathrm C$: $H_S=18$, $H_0=98$, $H(t)=18+80e^{-kt}$; determine $k$ from the temperature at another time, then solve $H(T)=20$: $20=18+80e^{-kT}$, $e^{-kT}=\frac{1}{40}$, $T=\frac{\ln40}{k}$. The point of such problems: first use one data set to fix $k$, then answer the prediction question.

## 4. Orthogonal trajectories

Given a family of curves $\mathcal F$, a curve intersecting every member of the family **orthogonally** is an orthogonal trajectory. Method: write the differential equation of the family as $y'=F(x,y)$; then orthogonal trajectories satisfy

$$\frac{dy}{dx}=-\frac{1}{F(x,y)}.$$

**Example** The family of lines through the origin $y=ax$ satisfies $y'=y/x$, so orthogonal trajectories satisfy $y'=-x/y$, i.e. $x\,dx+y\,dy=0$, with solution $x^2+y^2=C$ — a family of concentric circles, geometrically correct.

**Ex 3.1.14** The family of hyperbolas $xy=a$ ($a\neq0$): implicit differentiation gives $y+xy'=0\Rightarrow y'=-\frac{y}{x}$; orthogonal trajectories satisfy $y'=\frac{x}{y}$, i.e. $y\,dy=x\,dx\Rightarrow y^2=x^2+b$, so $y^2-x^2=b$ — a confocal family of hyperbolas, indeed the orthogonal family of $y=\pm\sqrt{x^2+b}$.

!!! note "Lecture reference"
    L49 §1.3 Applications (Thomas §9.1/§9.3, p3–25): population growth (p3–5), Ex 3.1.10 (p6–9), radioactivity (p10–13), Newton cooling (p14–16), Ex 3.1.12 (p17–19), orthogonal trajectories (p20–24), Ex 3.1.14 (p22–25). No corresponding homework.
