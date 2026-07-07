# 13.4 Motion in Space: Velocity and Acceleration
<!-- type: reading | example | exercise -->

<page type="reading">
<title>Velocity and Acceleration</title>
<description>Velocity, speed, and acceleration vectors; Newton's Second Law.</description>
<content>
In this section we show how the ideas of tangent and normal vectors and curvature can be used in physics to study the motion of an object, including its velocity and acceleration, along a space curve. In particular, we follow in the footsteps of Newton by using these methods to derive Kepler's First Law of planetary motion.

Suppose a particle moves through space so that its position vector at time \(t\) is \(\mathbf{r}(t)\). Notice from Figure 1 that, for small values of \(h\), the vector

\[
\frac{\mathbf{r}(t+h) - \mathbf{r}(t)}{h} \tag{1}
\]

approximates the direction of the particle moving along the curve \(\mathbf{r}(t)\). Its magnitude measures the size of the displacement vector per unit time. The vector (1) gives the average velocity over a time interval of length \(h\) and its limit is the <strong>velocity vector</strong> \(\mathbf{v}(t)\) at time \(t\):

\[
\mathbf{v}(t) = \lim_{h \to 0} \frac{\mathbf{r}(t+h) - \mathbf{r}(t)}{h} = \mathbf{r}'(t) \tag{2}
\]

Thus the velocity vector is also the tangent vector and points in the direction of the tangent line.

The <strong>speed</strong> of the particle at time \(t\) is the magnitude of the velocity vector, that is, \(|\mathbf{v}(t)|\). This is appropriate because, from (2) and from Equation 13.3.7, we have

\[
|\mathbf{v}(t)| = |\mathbf{r}'(t)| = \frac{ds}{dt} = \text{rate of change of distance with respect to time}
\]

As in the case of one-dimensional motion, the <strong>acceleration</strong> of the particle is defined as the derivative of the velocity:

\[
\mathbf{a}(t) = \mathbf{v}'(t) = \mathbf{r}''(t)
\]

In general, vector integrals allow us to recover velocity when acceleration is known and position when velocity is known:

\[
\mathbf{v}(t) = \mathbf{v}(t_0) + \int_{t_0}^t \mathbf{a}(u)\,du \qquad \mathbf{r}(t) = \mathbf{r}(t_0) + \int_{t_0}^t \mathbf{v}(u)\,du
\]

If the force that acts on a particle is known, then the acceleration can be found from <strong>Newton's Second Law of Motion</strong>. The vector version of this law states that if, at any time \(t\), a force \(\mathbf{F}(t)\) acts on an object of mass \(m\) producing an acceleration \(\mathbf{a}(t)\), then

\[
\mathbf{F}(t) = m\mathbf{a}(t)
\]
</content>
</page>

<page type="example">
<title>Example 1</title>
<description></description>
<content>
The position vector of an object moving in a plane is given by \(\mathbf{r}(t) = t^3\,\mathbf{i} + t^2\,\mathbf{j}\). Find its velocity, speed, and acceleration when \(t = 1\) and illustrate geometrically.

<strong>Solution.</strong> The velocity and acceleration at time \(t\) are

\[
\mathbf{v}(t) = \mathbf{r}'(t) = 3t^2\,\mathbf{i} + 2t\,\mathbf{j}
\]
\[
\mathbf{a}(t) = \mathbf{r}''(t) = 6t\,\mathbf{i} + 2\,\mathbf{j}
\]

and the speed is

\[
|\mathbf{v}(t)| = \sqrt{(3t^2)^2 + (2t)^2} = \sqrt{9t^4 + 4t^2}
\]

When \(t = 1\), we have

\[
\mathbf{v}(1) = 3\,\mathbf{i} + 2\,\mathbf{j} \qquad \mathbf{a}(1) = 6\,\mathbf{i} + 2\,\mathbf{j} \qquad |\mathbf{v}(1)| = \sqrt{13}
\]

These velocity and acceleration vectors are shown in Figure 2.
</content>
</page>

<page type="example">
<title>Example 2</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with position vector \(\mathbf{r}(t) = \langle t^2, e^t, te^t \rangle\).

<strong>Solution.</strong>

\[
\mathbf{v}(t) = \mathbf{r}'(t) = \langle 2t,\; e^t,\; (1+t)e^t \rangle
\]
\[
\mathbf{a}(t) = \mathbf{v}'(t) = \langle 2,\; e^t,\; (2+t)e^t \rangle
\]
\[
|\mathbf{v}(t)| = \sqrt{4t^2 + e^{2t} + (1+t)^2 e^{2t}}
\]
</content>
</page>

<page type="example">
<title>Example 3</title>
<description></description>
<content>
A moving particle starts at an initial position \(\mathbf{r}(0) = \langle 1, 0, 0\rangle\) with initial velocity \(\mathbf{v}(0) = \mathbf{i} - \mathbf{j} + \mathbf{k}\). Its acceleration is \(\mathbf{a}(t) = 4t\,\mathbf{i} + 6t\,\mathbf{j} + \mathbf{k}\). Find its velocity and position at time \(t\).

<strong>Solution.</strong> Since \(\mathbf{a}(t) = \mathbf{v}'(t)\), we have

\[
\mathbf{v}(t) = \int \mathbf{a}(t)\,dt = \int(4t\,\mathbf{i} + 6t\,\mathbf{j} + \mathbf{k})\,dt = 2t^2\,\mathbf{i} + 3t^2\,\mathbf{j} + t\,\mathbf{k} + \mathbf{C}
\]

To determine the value of the constant vector \(\mathbf{C}\), we use the fact that \(\mathbf{v}(0) = \mathbf{i} - \mathbf{j} + \mathbf{k}\). The preceding equation gives \(\mathbf{v}(0) = \mathbf{C}\), so \(\mathbf{C} = \mathbf{i} - \mathbf{j} + \mathbf{k}\) and

\[
\mathbf{v}(t) = 2t^2\,\mathbf{i} + 3t^2\,\mathbf{j} + t\,\mathbf{k} + \mathbf{i} - \mathbf{j} + \mathbf{k} = (2t^2+1)\,\mathbf{i} + (3t^2-1)\,\mathbf{j} + (t+1)\,\mathbf{k}
\]

Since \(\mathbf{v}(t) = \mathbf{r}'(t)\), we have

\[
\mathbf{r}(t) = \int \mathbf{v}(t)\,dt = \int\bigl[(2t^2+1)\,\mathbf{i} + (3t^2-1)\,\mathbf{j} + (t+1)\,\mathbf{k}\bigr]\,dt
\]
\[
= \left(\tfrac{2}{3}t^3 + t\right)\mathbf{i} + (t^3 - t)\,\mathbf{j} + \left(\tfrac{1}{2}t^2 + t\right)\mathbf{k} + \mathbf{D}
\]

Putting \(t = 0\), we find that \(\mathbf{D} = \mathbf{r}(0) = \mathbf{i}\), so the position at time \(t\) is given by

\[
\mathbf{r}(t) = \left(\tfrac{2}{3}t^3 + t + 1\right)\mathbf{i} + (t^3 - t)\,\mathbf{j} + \left(\tfrac{1}{2}t^2 + t\right)\mathbf{k}
\]
</content>
</page>

<page type="example">
<title>Example 4</title>
<description></description>
<content>
An object with mass \(m\) that moves in a circular path with constant angular speed \(\omega\) has position vector \(\mathbf{r}(t) = a\cos\omega t\,\mathbf{i} + a\sin\omega t\,\mathbf{j}\). Find the force acting on the object and show that it is directed toward the origin.

<strong>Solution.</strong> To find the force, we first need to know the acceleration:

\[
\mathbf{v}(t) = \mathbf{r}'(t) = -a\omega\sin\omega t\,\mathbf{i} + a\omega\cos\omega t\,\mathbf{j}
\]
\[
\mathbf{a}(t) = \mathbf{v}'(t) = -a\omega^2\cos\omega t\,\mathbf{i} - a\omega^2\sin\omega t\,\mathbf{j}
\]

Therefore Newton's Second Law gives the force as

\[
\mathbf{F}(t) = m\mathbf{a}(t) = -m\omega^2(a\cos\omega t\,\mathbf{i} + a\sin\omega t\,\mathbf{j})
\]

Notice that \(\mathbf{F}(t) = -m\omega^2\,\mathbf{r}(t)\). This shows that the force acts in the direction opposite to the radius vector \(\mathbf{r}(t)\) and therefore points toward the origin (see Figure 5). Such a force is called a <em>centripetal</em> (center-seeking) force.
</content>
</page>

<page type="reading">
<title>Projectile Motion</title>
<description>Position, parametric equations, and range formula for a projectile.</description>
<content>
When a projectile is fired with angle of elevation \(\alpha\) and initial speed \(v_0\), assuming air resistance is negligible and the only external force is gravity, the position function is

\[
\mathbf{r}(t) = -\tfrac{1}{2}gt^2\,\mathbf{j} + t\mathbf{v}_0 \tag{3}
\]

Writing \(|\mathbf{v}_0| = v_0\), so that \(\mathbf{v}_0 = v_0\cos\alpha\,\mathbf{i} + v_0\sin\alpha\,\mathbf{j}\), the parametric equations of the trajectory are

\[
x = (v_0\cos\alpha)\,t \qquad y = (v_0\sin\alpha)\,t - \tfrac{1}{2}g t^2 \tag{4}
\]

The horizontal distance \(d\) (the <em>range</em>) is the value of \(x\) when \(y = 0\). Setting \(y = 0\) gives \(t = 0\) or \(t = 2v_0\sin\alpha/g\). This second value then gives

\[
d = \frac{v_0^2\sin 2\alpha}{g}
\]

The range \(d\) has its maximum value when \(\sin 2\alpha = 1\), that is, \(\alpha = 45°\). (The path of the projectile is part of a parabola, since \(y\) is a quadratic function of \(x\).)

The derivation of these results is given in full in Example 5.
</content>
</page>

<page type="example">
<title>Example 5</title>
<description></description>
<content>
A projectile is fired with angle of elevation \(\alpha\) and initial velocity \(\mathbf{v}_0\). (See Figure 6.) Assuming that air resistance is negligible and the only external force is due to gravity, find the position function \(\mathbf{r}(t)\) of the projectile. What value of \(\alpha\) maximizes the range (the horizontal distance traveled)?

<strong>Solution.</strong> We set up the axes so that the projectile starts at the origin. Since the force due to gravity acts downward, we have

\[
\mathbf{F} = m\mathbf{a} = -mg\,\mathbf{j}
\]

where \(g = |\mathbf{a}| \approx 9.8\;\text{m/s}^2\). Thus \(\mathbf{a} = -g\,\mathbf{j}\).

Since \(\mathbf{v}'(t) = \mathbf{a}\), we have

\[
\mathbf{v}(t) = -gt\,\mathbf{j} + \mathbf{C}
\]

where \(\mathbf{C} = \mathbf{v}(0) = \mathbf{v}_0\). Therefore

\[
\mathbf{r}'(t) = \mathbf{v}(t) = -gt\,\mathbf{j} + \mathbf{v}_0
\]

Integrating again, we obtain

\[
\mathbf{r}(t) = -\tfrac{1}{2}gt^2\,\mathbf{j} + t\mathbf{v}_0 + \mathbf{D}
\]

But \(\mathbf{D} = \mathbf{r}(0) = \mathbf{0}\), so the position vector of the projectile is given by

\[
\mathbf{r}(t) = -\tfrac{1}{2}gt^2\,\mathbf{j} + t\mathbf{v}_0 \tag{3}
\]

If we write \(|\mathbf{v}_0| = v_0\) (the initial speed of the projectile), then \(\mathbf{v}_0 = v_0\cos\alpha\,\mathbf{i} + v_0\sin\alpha\,\mathbf{j}\) and Equation 3 becomes

\[
\mathbf{r}(t) = (v_0\cos\alpha)\,t\,\mathbf{i} + \left[(v_0\sin\alpha)\,t - \tfrac{1}{2}gt^2\right]\mathbf{j}
\]

The parametric equations of the trajectory are therefore

\[
x = (v_0\cos\alpha)\,t \qquad y = (v_0\sin\alpha)\,t - \tfrac{1}{2}gt^2 \tag{4}
\]

The horizontal distance \(d\) is the value of \(x\) when \(y = 0\). Setting \(y = 0\), we obtain \(t = 0\) or \(t = 2v_0\sin\alpha/g\). This second value then gives

\[
d = x = (v_0\cos\alpha)\frac{2v_0\sin\alpha}{g} = \frac{v_0^2(2\sin\alpha\cos\alpha)}{g} = \frac{v_0^2\sin 2\alpha}{g}
\]

Clearly, \(d\) has its maximum value when \(\sin 2\alpha = 1\), that is, \(\alpha = 45°\).
</content>
</page>

<page type="example">
<title>Example 6</title>
<description></description>
<content>
A projectile is fired with muzzle speed 150 m/s and angle of elevation 45° from a position 10 m above ground level. Where does the projectile hit the ground, and with what speed?

<strong>Solution.</strong> If we place the origin at ground level, then the initial position of the projectile is \((0, 10)\) and so we need to adjust Equations 4 by adding 10 to the expression for \(y\). With \(v_0 = 150\;\text{m/s}\), \(\alpha = 45°\), and \(g = 9.8\;\text{m/s}^2\), we have

\[
x = 150\cos(45°)\,t = 75\sqrt{2}\,t
\]
\[
y = 10 + 150\sin(45°)\,t - \tfrac{1}{2}(9.8)t^2 = 10 + 75\sqrt{2}\,t - 4.9t^2
\]

Impact occurs when \(y = 0\), that is, \(4.9t^2 - 75\sqrt{2}\,t - 10 = 0\). Using the quadratic formula (and taking only the positive value of \(t\)), we get

\[
t = \frac{75\sqrt{2} + \sqrt{11{,}250 + 196}}{9.8} \approx 21.74
\]

Then \(x \approx 75\sqrt{2}\,(21.74) \approx 2306\), so the projectile hits the ground about 2306 m away.

The velocity of the projectile is

\[
\mathbf{v}(t) = \mathbf{r}'(t) = 75\sqrt{2}\,\mathbf{i} + (75\sqrt{2} - 9.8t)\,\mathbf{j}
\]

So its speed at impact is

\[
|\mathbf{v}(21.74)| = \sqrt{(75\sqrt{2})^2 + (75\sqrt{2} - 9.8\cdot 21.74)^2} \approx 151\;\text{m/s}
\]
</content>
</page>

<page type="reading">
<title>Tangential and Normal Components of Acceleration</title>
<description>Decomposing acceleration into tangential and normal components.</description>
<content>
When we study the motion of a particle, it is often useful to resolve the acceleration into two components, one in the direction of the tangent and the other in the direction of the normal. If we write \(v = |\mathbf{v}|\) for the speed of the particle, then

\[
\mathbf{T}(t) = \frac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|} = \frac{\mathbf{v}(t)}{|\mathbf{v}(t)|} = \frac{\mathbf{v}}{v}
\]

and so \(\mathbf{v} = v\mathbf{T}\).

If we differentiate both sides of this equation with respect to \(t\), we get

\[
\mathbf{a} = \mathbf{v}' = v'\mathbf{T} + v\mathbf{T}' \tag{5}
\]

If we use the expression for the curvature given by Equation 13.3.9, then we have

\[
\kappa = \frac{|\mathbf{T}'|}{|\mathbf{r}'|} = \frac{|\mathbf{T}'|}{v} \qquad \text{so} \qquad |\mathbf{T}'| = \kappa v \tag{6}
\]

The unit normal vector was defined in the preceding section as \(\mathbf{N} = \mathbf{T}'/|\mathbf{T}'|\), so (6) gives

\[
\mathbf{T}' = |\mathbf{T}'|\mathbf{N} = \kappa v\mathbf{N}
\]

and Equation 5 becomes

\[
\mathbf{a} = v'\mathbf{T} + \kappa v^2\mathbf{N} \tag{7}
\]

Writing \(a_T\) and \(a_N\) for the <strong>tangential</strong> and <strong>normal</strong> components of acceleration, we have \(\mathbf{a} = a_T\mathbf{T} + a_N\mathbf{N}\), where

\[
a_T = v' \qquad \text{and} \qquad a_N = \kappa v^2 \tag{8}
\]

This resolution is illustrated in Figure 7.

The tangential component of acceleration is \(v'\), the rate of change of speed, and the normal component of acceleration is \(\kappa v^2\), the curvature times the square of the speed. If we think of a passenger in a car — a sharp turn in a road means a large value of the curvature \(\kappa\), so the component of the acceleration perpendicular to the motion is large and the passenger is thrown against a car door. High speed around the turn has the same effect; in fact, if you double your speed, \(a_N\) is increased by a factor of 4.

Although we have expressions for the tangential and normal components of acceleration in Equations 8, it's desirable to have expressions that depend only on \(\mathbf{r}\), \(\mathbf{r}'\), and \(\mathbf{r}''\). Taking the dot product of \(\mathbf{v} = v\mathbf{T}\) with \(\mathbf{a}\) as given by Equation 7:

\[
\mathbf{v}\cdot\mathbf{a} = vv'\mathbf{T}\cdot\mathbf{T} + \kappa v^3\mathbf{T}\cdot\mathbf{N} = vv' \qquad (\text{since }\mathbf{T}\cdot\mathbf{T}=1\text{ and }\mathbf{T}\cdot\mathbf{N}=0)
\]

Therefore

\[
a_T = v' = \frac{\mathbf{v}\cdot\mathbf{a}}{v} = \frac{\mathbf{r}'(t)\cdot\mathbf{r}''(t)}{|\mathbf{r}'(t)|} \tag{9}
\]

Using the formula for curvature given by Theorem 13.3.10, we have

\[
a_N = \kappa v^2 = \frac{|\mathbf{r}'(t)\times\mathbf{r}''(t)|}{|\mathbf{r}'(t)|^3}\,|\mathbf{r}'(t)|^2 = \frac{|\mathbf{r}'(t)\times\mathbf{r}''(t)|}{|\mathbf{r}'(t)|} \tag{10}
\]
</content>
</page>

<page type="example">
<title>Example 7</title>
<description></description>
<content>
A particle moves with position function \(\mathbf{r}(t) = \langle t^2, t^2, t^3 \rangle\). Find the tangential and normal components of acceleration.

<strong>Solution.</strong>

\[
\mathbf{r}(t) = t^2\,\mathbf{i} + t^2\,\mathbf{j} + t^3\,\mathbf{k}
\]
\[
\mathbf{r}'(t) = 2t\,\mathbf{i} + 2t\,\mathbf{j} + 3t^2\,\mathbf{k}
\]
\[
\mathbf{r}''(t) = 2\,\mathbf{i} + 2\,\mathbf{j} + 6t\,\mathbf{k}
\]
\[
|\mathbf{r}'(t)| = \sqrt{8t^2 + 9t^4}
\]

Therefore Equation 9 gives the tangential component as

\[
a_T = \frac{\mathbf{r}'(t)\cdot\mathbf{r}''(t)}{|\mathbf{r}'(t)|} = \frac{8t + 18t^3}{\sqrt{8t^2 + 9t^4}}
\]

Since

\[
\mathbf{r}'(t)\times\mathbf{r}''(t) = \begin{vmatrix}\mathbf{i} & \mathbf{j} & \mathbf{k} \\ 2t & 2t & 3t^2 \\ 2 & 2 & 6t\end{vmatrix} = 6t^2\,\mathbf{i} - 6t^2\,\mathbf{j}
\]

Equation 10 gives the normal component as

\[
a_N = \frac{|\mathbf{r}'(t)\times\mathbf{r}''(t)|}{|\mathbf{r}'(t)|} = \frac{6\sqrt{2}\,t^2}{\sqrt{8t^2 + 9t^4}}
\]
</content>
</page>

<page type="reading">
<title>Kepler's Laws of Planetary Motion</title>
<description>Kepler's three laws and proof of the First Law from Newton's Laws.</description>
<content>
We now describe one of the great accomplishments of calculus by showing how the material of this chapter can be used to prove Kepler's laws of planetary motion. After 20 years of studying the astronomical observations of the Danish astronomer Tycho Brahe, the German mathematician and astronomer Johannes Kepler (1571–1630) formulated the following three laws.

<blockquote>
<strong>Kepler's Laws</strong>

<ol>
<li>A planet revolves around the sun in an elliptical orbit with the sun at one focus.</li>
<li>The line joining the sun to a planet sweeps out equal areas in equal times.</li>
<li>The square of the period of revolution of a planet is proportional to the cube of the length of the major axis of its orbit.</li>
</ol>
</blockquote>

In his book <em>Principia Mathematica</em> of 1687, Sir Isaac Newton was able to show that these three laws are consequences of two of his own laws, the Second Law of Motion and the Law of Universal Gravitation. In what follows we prove Kepler's First Law. The remaining laws are left as exercises (with hints).

Since the gravitational force of the sun on a planet is so much larger than the forces exerted by other celestial bodies, we can safely ignore all bodies in the universe except the sun and one planet revolving about it. We use a coordinate system with the sun at the origin and we let \(\mathbf{r} = \mathbf{r}(t)\) be the position vector of the planet. The velocity vector is \(\mathbf{v} = \mathbf{r}'\) and the acceleration vector is \(\mathbf{a} = \mathbf{r}''\). We use the following laws of Newton:

\[
\text{Second Law of Motion:} \qquad \mathbf{F} = m\mathbf{a}
\]
\[
\text{Law of Gravitation:} \qquad \mathbf{F} = -\frac{GMm}{r^3}\mathbf{r} = -\frac{GMm}{r^2}\mathbf{u}
\]

where \(\mathbf{F}\) is the gravitational force on the planet, \(m\) and \(M\) are the masses of the planet and the sun, \(G\) is the gravitational constant, \(r = |\mathbf{r}|\), and \(\mathbf{u} = (1/r)\mathbf{r}\) is the unit vector in the direction of \(\mathbf{r}\).

We first show that the planet moves in one plane. By equating the expressions for \(\mathbf{F}\) in Newton's two laws, we find that

\[
\mathbf{a} = -\frac{GM}{r^3}\,\mathbf{r}
\]

and so \(\mathbf{a}\) is parallel to \(\mathbf{r}\). It follows that \(\mathbf{r}\times\mathbf{a} = \mathbf{0}\). We use Formula 5 in Theorem 13.2.3 to write

\[
\frac{d}{dt}(\mathbf{r}\times\mathbf{v}) = \mathbf{r}'\times\mathbf{v} + \mathbf{r}\times\mathbf{v}' = \mathbf{v}\times\mathbf{v} + \mathbf{r}\times\mathbf{a} = \mathbf{0} + \mathbf{0} = \mathbf{0}
\]

Therefore \(\mathbf{r}\times\mathbf{v} = \mathbf{h}\) where \(\mathbf{h}\) is a constant vector. (We may assume that \(\mathbf{h}\neq\mathbf{0}\); that is, \(\mathbf{r}\) and \(\mathbf{v}\) are not parallel.) This means that the vector \(\mathbf{r} = \mathbf{r}(t)\) is perpendicular to \(\mathbf{h}\) for all values of \(t\), so the planet always lies in the plane through the origin perpendicular to \(\mathbf{h}\). Thus the orbit of the planet is a plane curve.

To prove Kepler's First Law we rewrite the vector \(\mathbf{h}\) as follows:

\[
\mathbf{h} = \mathbf{r}\times\mathbf{v} = \mathbf{r}\times\mathbf{r}' = r\mathbf{u}\times(r\mathbf{u})' = r\mathbf{u}\times(r\mathbf{u}' + r'\mathbf{u})
\]
\[
= r^2(\mathbf{u}\times\mathbf{u}') + rr'(\mathbf{u}\times\mathbf{u}) = r^2(\mathbf{u}\times\mathbf{u}')
\]

Then

\[
\mathbf{a}\times\mathbf{h} = -\frac{GM}{r^2}\,\mathbf{u}\times(r^2(\mathbf{u}\times\mathbf{u}')) = -GM\,\mathbf{u}\times(\mathbf{u}\times\mathbf{u}')
\]
\[
= -GM[(\mathbf{u}\cdot\mathbf{u}')\mathbf{u} - (\mathbf{u}\cdot\mathbf{u})\mathbf{u}'] \qquad (\text{by Theorem 12.4.11, Property 6})
\]

But \(\mathbf{u}\cdot\mathbf{u} = |\mathbf{u}|^2 = 1\) and, since \(|\mathbf{u}(t)| = 1\), it follows from Example 13.2.4 that \(\mathbf{u}\cdot\mathbf{u}' = 0\). Therefore

\[
\mathbf{a}\times\mathbf{h} = GM\,\mathbf{u}'
\]

and so \((\mathbf{v}\times\mathbf{h})' = \mathbf{v}'\times\mathbf{h} = \mathbf{a}\times\mathbf{h} = GM\,\mathbf{u}'\).

Integrating both sides of this equation, we get

\[
\mathbf{v}\times\mathbf{h} = GM\,\mathbf{u} + \mathbf{c} \tag{11}
\]

where \(\mathbf{c}\) is a constant vector.

At this point it is convenient to choose the coordinate axes so that the standard basis vector \(\mathbf{k}\) points in the direction of the vector \(\mathbf{h}\). Then the planet moves in the \(xy\)-plane. Since both \(\mathbf{v}\times\mathbf{h}\) and \(\mathbf{u}\) are perpendicular to \(\mathbf{h}\), Equation 11 shows that \(\mathbf{c}\) lies in the \(xy\)-plane. This means that we can choose the \(x\)- and \(y\)-axes so that the vector \(\mathbf{i}\) lies in the direction of \(\mathbf{c}\), as shown in Figure 8.

If \(\theta\) is the angle between \(\mathbf{c}\) and \(\mathbf{r}\), then \((r, \theta)\) are polar coordinates of the planet. From Equation 11 we have

\[
\mathbf{r}\cdot(\mathbf{v}\times\mathbf{h}) = \mathbf{r}\cdot(GM\,\mathbf{u}+\mathbf{c}) = GM\,\mathbf{r}\cdot\mathbf{u} + \mathbf{r}\cdot\mathbf{c}
\]
\[
= GMr\,\mathbf{u}\cdot\mathbf{u} + |\mathbf{r}||\mathbf{c}|\cos\theta = GMr + rc\cos\theta
\]

where \(c = |\mathbf{c}|\). Then

\[
r = \frac{\mathbf{r}\cdot(\mathbf{v}\times\mathbf{h})}{GM + c\cos\theta} = \frac{1}{GM}\cdot\frac{\mathbf{r}\cdot(\mathbf{v}\times\mathbf{h})}{1+e\cos\theta}
\]

where \(e = c/(GM)\). But

\[
\mathbf{r}\cdot(\mathbf{v}\times\mathbf{h}) = (\mathbf{r}\times\mathbf{v})\cdot\mathbf{h} = \mathbf{h}\cdot\mathbf{h} = |\mathbf{h}|^2 = h^2
\]

where \(h = |\mathbf{h}|\). So \(r = h^2/(GM)/(1+e\cos\theta)\). Writing \(d = h^2/c\), we obtain the equation

\[
r = \frac{ed}{1 + e\cos\theta} \tag{12}
\]

Comparing with Theorem 10.6.6, we see that Equation 12 is the polar equation of a conic section with focus at the origin and eccentricity \(e\). We know that the orbit of a planet is a closed curve and so the conic must be an ellipse.

This completes the derivation of Kepler's First Law. The derivation of the Second and Third Laws is guided in the Applied Project following the exercises.
</content>
</page>

<page type="exercise">
<title>Exercise 1</title>
<description></description>
<content>
The table gives coordinates of a particle moving through space along a smooth curve.

<table>
<tr><th>\(t\)</th><th>\(x\)</th><th>\(y\)</th><th>\(z\)</th></tr>
<tr><td>0</td><td>2.7</td><td>9.8</td><td>3.7</td></tr>
<tr><td>0.5</td><td>3.5</td><td>7.2</td><td>3.3</td></tr>
<tr><td>1.0</td><td>4.5</td><td>6.0</td><td>3.0</td></tr>
<tr><td>1.5</td><td>5.9</td><td>6.4</td><td>2.8</td></tr>
<tr><td>2.0</td><td>7.3</td><td>7.8</td><td>2.7</td></tr>
</table>

(a) Find the average velocities over the time intervals \([0,\,1]\), \([0.5,\,1]\), \([1,\,2]\), and \([1,\,1.5]\).

(b) Estimate the velocity and speed of the particle at \(t = 1\).
</content>
</page>

<page type="exercise">
<title>Exercise 2</title>
<description></description>
<content>
The figure shows the path of a particle that moves with position vector \(\mathbf{r}(t)\) at time \(t\). [See textbook Figure for Exercise 2. The figure shows the curve in the \(xy\)-plane with position vectors \(\mathbf{r}(1.5)\), \(\mathbf{r}(2)\), and \(\mathbf{r}(2.4)\) indicated.]

(a) Draw a vector that represents the average velocity of the particle over the time interval \(2 \leq t \leq 2.4\).

(b) Draw a vector that represents the average velocity over the time interval \(1.5 \leq t \leq 2\).

(c) Write an expression for the velocity vector \(\mathbf{v}(2)\).

(d) Draw an approximation to the vector \(\mathbf{v}(2)\) and estimate the speed of the particle at \(t = 2\).
</content>
</page>

<page type="exercise">
<title>Exercise 3</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of \(t\).

\[\mathbf{r}(t) = \langle -\tfrac{1}{2}t^2,\; t \rangle, \quad t = 2\]
</content>
</page>

<page type="exercise">
<title>Exercise 4</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of \(t\).

\[\mathbf{r}(t) = \langle t^2,\; 1/t^2 \rangle, \quad t = 1\]
</content>
</page>

<page type="exercise">
<title>Exercise 5</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of \(t\).

\[\mathbf{r}(t) = 3\cos t\,\mathbf{i} + 2\sin t\,\mathbf{j}, \quad t = \pi/3\]
</content>
</page>

<page type="exercise">
<title>Exercise 6</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of \(t\).

\[\mathbf{r}(t) = e^t\,\mathbf{i} + e^{2t}\,\mathbf{j}, \quad t = 0\]
</content>
</page>

<page type="exercise">
<title>Exercise 7</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of \(t\).

\[\mathbf{r}(t) = t\,\mathbf{i} + t^2\,\mathbf{j} + 2\,\mathbf{k}, \quad t = 1\]
</content>
</page>

<page type="exercise">
<title>Exercise 8</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of \(t\).

\[\mathbf{r}(t) = t\,\mathbf{i} + 2\cos t\,\mathbf{j} + \sin t\,\mathbf{k}, \quad t = 0\]
</content>
</page>

<page type="exercise">
<title>Exercise 9</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function.

\[\mathbf{r}(t) = \langle t^2 + t,\; t^2 - t,\; t^3 \rangle\]
</content>
</page>

<page type="exercise">
<title>Exercise 10</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function.

\[\mathbf{r}(t) = \langle 2\cos t,\; 3t,\; 2\sin t \rangle\]
</content>
</page>

<page type="exercise">
<title>Exercise 11</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function.

\[\mathbf{r}(t) = \sqrt{2}\,t\,\mathbf{i} + e^t\,\mathbf{j} + e^{-t}\,\mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 12</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function.

\[\mathbf{r}(t) = t^2\,\mathbf{i} + 2t\,\mathbf{j} + \ln t\,\mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 13</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function.

\[\mathbf{r}(t) = e^t(\cos t\,\mathbf{i} + \sin t\,\mathbf{j} + t\,\mathbf{k})\]
</content>
</page>

<page type="exercise">
<title>Exercise 14</title>
<description></description>
<content>
Find the velocity, acceleration, and speed of a particle with the given position function.

\[\mathbf{r}(t) = \langle t^2,\; \sin t - t\cos t,\; \cos t + t\sin t \rangle, \quad t \geq 0\]
</content>
</page>

<page type="exercise">
<title>Exercise 15</title>
<description></description>
<content>
Find the velocity and position vectors of a particle that has the given acceleration and the given initial velocity and position.

\[\mathbf{a}(t) = 2\,\mathbf{i} + 2t\,\mathbf{k},\quad \mathbf{v}(0) = 3\,\mathbf{i} - \mathbf{j},\quad \mathbf{r}(0) = \mathbf{j} + \mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 16</title>
<description></description>
<content>
Find the velocity and position vectors of a particle that has the given acceleration and the given initial velocity and position.

\[\mathbf{a}(t) = \sin t\,\mathbf{i} + 2\cos t\,\mathbf{j} + 6t\,\mathbf{k},\quad \mathbf{v}(0) = -\mathbf{k},\quad \mathbf{r}(0) = \mathbf{j} - 4\,\mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 17</title>
<description></description>
<content>
(a) Find the position vector of a particle that has the given acceleration and the specified initial velocity and position. (b) Use a computer to graph the path of the particle.

\[\mathbf{a}(t) = 2t\,\mathbf{i} + \sin t\,\mathbf{j} + \cos 2t\,\mathbf{k},\quad \mathbf{v}(0) = \mathbf{i},\quad \mathbf{r}(0) = \mathbf{j}\]
</content>
</page>

<page type="exercise">
<title>Exercise 18</title>
<description></description>
<content>
(a) Find the position vector of a particle that has the given acceleration and the specified initial velocity and position. (b) Use a computer to graph the path of the particle.

\[\mathbf{a}(t) = t\,\mathbf{i} + e^t\,\mathbf{j} + e^{-t}\,\mathbf{k},\quad \mathbf{v}(0) = \mathbf{k},\quad \mathbf{r}(0) = \mathbf{j} + \mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 19</title>
<description></description>
<content>
The position function of a particle is given by \(\mathbf{r}(t) = \langle t^2, 5t, t^2 - 16t\rangle\). When is the speed a minimum?
</content>
</page>

<page type="exercise">
<title>Exercise 20</title>
<description></description>
<content>
What force is required so that a particle of mass \(m\) has the position function \(\mathbf{r}(t) = t^3\,\mathbf{i} + t^2\,\mathbf{j} + t^3\,\mathbf{k}\)?
</content>
</page>

<page type="exercise">
<title>Exercise 21</title>
<description></description>
<content>
A force with magnitude 20 N acts directly upward from the \(xy\)-plane on an object with mass 4 kg. The object starts at the origin with initial velocity \(\mathbf{v}(0) = \mathbf{i} - \mathbf{j}\). Find its position function and its speed at time \(t\).
</content>
</page>

<page type="exercise">
<title>Exercise 22</title>
<description></description>
<content>
Show that if a particle moves with constant speed, then the velocity and acceleration vectors are orthogonal.
</content>
</page>

<page type="exercise">
<title>Exercise 23</title>
<description></description>
<content>
A projectile is fired with an initial speed of 200 m/s and angle of elevation 60°. Find (a) the range of the projectile, (b) the maximum height reached, and (c) the speed at impact.
</content>
</page>

<page type="exercise">
<title>Exercise 24</title>
<description></description>
<content>
Rework Exercise 23 if the projectile is fired from a position 100 m above the ground.

[Exercise 23: A projectile is fired with an initial speed of 200 m/s and angle of elevation 60°. Find (a) the range of the projectile, (b) the maximum height reached, and (c) the speed at impact.]
</content>
</page>

<page type="exercise">
<title>Exercise 25</title>
<description></description>
<content>
A ball is thrown at an angle of 45° to the ground. If the ball lands 90 m away, what was the initial speed of the ball?
</content>
</page>

<page type="exercise">
<title>Exercise 26</title>
<description></description>
<content>
A projectile is fired from a tank with initial speed 400 m/s. Find two angles of elevation that can be used to hit a target 3000 m away.
</content>
</page>

<page type="exercise">
<title>Exercise 27</title>
<description></description>
<content>
A rifle is fired with angle of elevation 36°. What is the muzzle speed if the maximum height of the bullet is 1600 ft?
</content>
</page>

<page type="exercise">
<title>Exercise 28</title>
<description></description>
<content>
A batter hits a baseball 3 ft above the ground toward the center field fence, which is 10 ft high and 400 ft from home plate. The ball leaves the bat with speed 115 ft/s at an angle 50° above the horizontal. Is it a home run? (In other words, does the ball clear the fence?)
</content>
</page>

<page type="exercise">
<title>Exercise 29</title>
<description></description>
<content>
A medieval city has the shape of a square and is protected by walls with length 500 m and height 15 m. You are the commander of an attacking army and the closest you can get to the wall is 100 m. Your plan is to set fire to the city by catapulting heated rocks over the wall (with an initial speed of 80 m/s). At what range of angles should you tell your men to set the catapult? (Assume the path of the rocks is perpendicular to the wall.)
</content>
</page>

<page type="exercise">
<title>Exercise 30</title>
<description></description>
<content>
Show that a projectile reaches three-quarters of its maximum height in half the time needed to reach its maximum height.
</content>
</page>

<page type="exercise">
<title>Exercise 31</title>
<description></description>
<content>
A ball is thrown eastward into the air from the origin (in the direction of the positive \(x\)-axis). The initial velocity is \(50\,\mathbf{i} + 80\,\mathbf{k}\), with speed measured in feet per second. The spin of the ball results in a southward acceleration of \(4\;\text{ft/s}^2\), so the acceleration vector is \(\mathbf{a} = -4\,\mathbf{j} - 32\,\mathbf{k}\). Where does the ball land and with what speed?
</content>
</page>

<page type="exercise">
<title>Exercise 32</title>
<description></description>
<content>
A ball with mass 0.8 kg is thrown southward into the air with a speed of 30 m/s at an angle of 30° to the ground. A west wind applies a steady force of 4 N to the ball in an easterly direction. Where does the ball land and with what speed?
</content>
</page>

<page type="exercise">
<title>Exercise 33</title>
<description></description>
<content>
Water traveling along a straight portion of a river normally flows fastest in the middle, and the speed slows to almost zero at the banks. Consider a long straight stretch of river flowing north, with parallel banks 40 m apart. If the maximum water speed is 3 m/s, we can use a quadratic function as a basic model for the rate of water flow \(x\) units from the west bank:

\[
f(x) = \frac{3}{400}\,x(40 - x)
\]

(a) A boat proceeds at a constant speed of 5 m/s from a point \(A\) on the west bank while maintaining a heading perpendicular to the bank. How far down the river on the opposite bank will the boat touch shore? Graph the path of the boat.

(b) Suppose we would like to pilot the boat to land at the point \(B\) on the east bank directly opposite \(A\). If we maintain a constant speed of 5 m/s and a constant heading, find the angle at which the boat should head. Then graph the actual path the boat follows. Does the path seem realistic?
</content>
</page>

<page type="exercise">
<title>Exercise 34</title>
<description></description>
<content>
Another reasonable model for the water speed of the river in Exercise 33 is a sine function:

\[
f(x) = 3\sin\!\left(\frac{\pi x}{40}\right)
\]

If a boater would like to cross the river from \(A\) to \(B\) with constant heading and a constant speed of 5 m/s, determine the angle at which the boat should head.
</content>
</page>

<page type="exercise">
<title>Exercise 35</title>
<description></description>
<content>
A particle has position function \(\mathbf{r}(t)\). If \(\mathbf{r}'(t) = \mathbf{c}\times\mathbf{r}(t)\), where \(\mathbf{c}\) is a constant vector, describe the path of the particle.
</content>
</page>

<page type="exercise">
<title>Exercise 36</title>
<description></description>
<content>
(a) If a particle moves along a straight line, what can you say about its acceleration vector?

(b) If a particle moves with constant speed along a curve, what can you say about its acceleration vector?
</content>
</page>

<page type="exercise">
<title>Exercise 37</title>
<description></description>
<content>
Find the tangential and normal components of the acceleration vector.

\[\mathbf{r}(t) = (t^2+1)\,\mathbf{i} + t^3\,\mathbf{j}, \quad t \geq 0\]
</content>
</page>

<page type="exercise">
<title>Exercise 38</title>
<description></description>
<content>
Find the tangential and normal components of the acceleration vector.

\[\mathbf{r}(t) = 2t^2\,\mathbf{i} + \left(\tfrac{2}{3}t^3 - 2t\right)\mathbf{j}\]
</content>
</page>

<page type="exercise">
<title>Exercise 39</title>
<description></description>
<content>
Find the tangential and normal components of the acceleration vector.

\[\mathbf{r}(t) = \cos t\,\mathbf{i} + \sin t\,\mathbf{j} + t\,\mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 40</title>
<description></description>
<content>
Find the tangential and normal components of the acceleration vector.

\[\mathbf{r}(t) = t\,\mathbf{i} + 2e^t\,\mathbf{j} + e^{2t}\,\mathbf{k}\]
</content>
</page>

<page type="exercise">
<title>Exercise 41</title>
<description></description>
<content>
Find the tangential and normal components of the acceleration vector at the given point.

\[\mathbf{r}(t) = \ln t\,\mathbf{i} + (t^2 + 3t)\,\mathbf{j} + 4\sqrt{t}\,\mathbf{k},\quad (0,\,4,\,4)\]
</content>
</page>

<page type="exercise">
<title>Exercise 42</title>
<description></description>
<content>
Find the tangential and normal components of the acceleration vector at the given point.

\[\mathbf{r}(t) = \frac{1}{t}\,\mathbf{i} + \frac{1}{t^2}\,\mathbf{j} + \frac{1}{t^3}\,\mathbf{k},\quad (1,\,1,\,1)\]
</content>
</page>

<page type="exercise">
<title>Exercise 43</title>
<description></description>
<content>
The magnitude of the acceleration vector \(\mathbf{a}\) is \(10\;\text{cm/s}^2\). Use the figure to estimate the tangential and normal components of \(\mathbf{a}\). [See textbook Figure for Exercise 43, which shows the acceleration vector drawn on a curve in the \(xy\)-plane.]
</content>
</page>

<page type="exercise">
<title>Exercise 44</title>
<description></description>
<content>
If a particle with mass \(m\) moves with position vector \(\mathbf{r}(t)\), then its <strong>angular momentum</strong> is defined as \(\mathbf{L}(t) = m\,\mathbf{r}(t)\times\mathbf{v}(t)\) and its <strong>torque</strong> as \(\boldsymbol{\tau}(t) = m\,\mathbf{r}(t)\times\mathbf{a}(t)\). Show that \(\mathbf{L}'(t) = \boldsymbol{\tau}(t)\). Deduce that if \(\boldsymbol{\tau}(t) = \mathbf{0}\) for all \(t\), then \(\mathbf{L}(t)\) is constant. (This is the <em>law of conservation of angular momentum</em>.)
</content>
</page>

<page type="exercise">
<title>Exercise 45</title>
<description></description>
<content>
The position function of a spaceship is

\[
\mathbf{r}(t) = (3+t)\,\mathbf{i} + (2 + \ln t)\,\mathbf{j} + \left(7 - \frac{4}{t^2+1}\right)\mathbf{k}
\]

and the coordinates of a space station are \((6, 4, 9)\). The captain wants the spaceship to coast into the space station. When should the engines be turned off?
</content>
</page>

<page type="exercise">
<title>Exercise 46</title>
<description></description>
<content>
A rocket burning its onboard fuel while moving through space has velocity \(\mathbf{v}(t)\) and mass \(m(t)\) at time \(t\). If the exhaust gases escape with velocity \(\mathbf{v}_e\) relative to the rocket, it can be deduced from Newton's Second Law of Motion that

\[
m\frac{d\mathbf{v}}{dt} = \frac{dm}{dt}\,\mathbf{v}_e
\]

(a) Show that \(\displaystyle\mathbf{v}(t) = \mathbf{v}(0) - \ln\frac{m(0)}{m(t)}\,\mathbf{v}_e\).

(b) For the rocket to accelerate in a straight line from rest to twice the speed of its own exhaust gases, what fraction of its initial mass would the rocket have to burn as fuel?
</content>
</page>