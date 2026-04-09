# NspireUndeterminedCoefficientsSolver
Simple python script with no dependencies, able to find yp(x), yp'(x), and yp''(x) for calculating y(x) in the Undetermined Coefficients method. This Script supports exponential, logarithmic, and oscillating functions in g(x).

**Homogeneous of 1st Order**

Must be same degree

y=vx

dy=x(dv)+v(dx)


================================

**Undetermined Coefficients**

ay'' + by' + cy = g(x)


General Solution

y(x) = yp(x) + yc(x)


A. Homogenous, yc(x)

ay'' + by' + cy = 0

solve for solutions, then plug in


B. 1. Homogeneous of 2nd Order

ar^2 + br + c = 0

find sols

y=C1*e ^r1*x + C2*e^r2*x 


1.1. Complex Complementary

for alpha * beta √(−1)

yc(x) = e^(al *x)(C1*Cos(Beta * x)+ C2*Sin(Beta *x))


1.2 Repeated Root

y_c(x) = C1*e^r1*x + C2*x*e^r2*x


2. Find yp(x)


2.1 Script to find yp(x), yp'(x), yp''(x)


2.2 Plug all into original function with given g(x)


2.3 Solve for unknown variables


_Solution_

y(x) = yp(x) + yc(x)

================================

**Springs and RLC**

_mass-spring system_

m * x'' + kx = 0

k = spring constant

m = w / g

w = weight (lb)

g = gravity (ft/s^2) (default: 32 ft / s^2)

_angular frequency_ (rad / s)

√(((k)/(m)))

_period_ (T)

((2*π)/(angfreq))

_Newton's second law_

F = mx''(t)

_Dampened mass-spring system_

mx'' + Bx' + kx = 0

B is the damping constant, multiplier of velocity.

================================

**LRC Circuits**

Lq'' + Rq' + 1/c * q = E(t)

q(t) = charge

i(t) = q'(t) = current

================================

**Variation of Parameters**


1. Homogenous, yc(x)

ay'' + by' + cy = 0

solve for solutions, then plug in

2.
C1 -> u1 C1's coeff -> y1

C2 -> u2 C2's coeff -> y2


3. Wronskian

u1 = -Int( ( y2 * g(x)) / (W (y1, y2)) )

u2 = Int( ( y1 * g(x)) / (W (y1, y2)) )


W(y1, y2) = det[y1, y2]
              [y1', y2']
              

4.

yp = u1 * y1 + u2 * y2
