# NspireUndeterminedCoefficientsSolver
Simple python script with no dependencies, able to find yp(x), yp'(x), and yp''(x) for calculating y(x) in the Undetermined Coefficients method. This Script supports exponential, logarithmic, and oscillating functions in g(x).

**Homogenous, 2nd order rules**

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

Solution
y(x) = yp(x) + yc(x)

**This script can be used to calculate the motion of a Dampened mass-spring system with applied external forces**
_Springs and RLC_

>>> mass-spring system
m * x'' + kx = 0
k = spring constant
m = w / g
w = weight (lb)
g = gravity (ft/s^2) (default: 32 ft / s^2)

>>> angular frequency (rad / s)
√(((k)/(m)))
>>> period (T)
((2*π)/(angfreq))

>>> Newton's second law
F = mx''(t)

>>> Dampened mass-spring system
mx'' + Bx' + kx = F
B is the damping constant, multiplier of velocity.
F represents an external applied force.
