
# ==========================================
# PYTHON MATH MODULE
# ==========================================

import math

# 1. BASIC MATHEMATICAL FUNCTIONS

a = 25
b = 4

print("Square Root:", math.sqrt(a))
print("Power:", math.pow(a, b))
print("Absolute Value:", math.fabs(-25))
print("Factorial:", math.factorial(5))


# 2. CEIL, FLOOR AND TRUNC

print("Ceil:", math.ceil(4.2))
print("Floor:", math.floor(4.8))
print("Trunc:", math.trunc(4.9))


# 3. GCD AND LCM

print("GCD:", math.gcd(12, 18))
print("LCM:", math.lcm(12, 18))


# 4. ROUNDING FUNCTIONS

print("Round:", round(4.567, 2))
print("Ceiling:", math.ceil(5.2))
print("Floor:", math.floor(5.8))


# 5. LOGARITHMIC FUNCTIONS

print("Natural Log:", math.log(10))
print("Log Base 10:", math.log10(100))
print("Log Base 2:", math.log2(8))


# 6. TRIGONOMETRIC FUNCTIONS
# Values are in radians

angle = math.radians(30)

print("Sin:", math.sin(angle))
print("Cos:", math.cos(angle))
print("Tan:", math.tan(angle))

# Convert radians into degrees
print("Degrees:", math.degrees(math.pi))

# Convert degrees into radians
print("Radians:", math.radians(180))


# 7. INVERSE TRIGONOMETRIC FUNCTIONS

print("ASin:", math.asin(0.5))
print("ACos:", math.acos(0.5))
print("ATan:", math.atan(1))


# 8. HYPERBOLIC FUNCTIONS

print("Sinh:", math.sinh(1))
print("Cosh:", math.cosh(1))
print("Tanh:", math.tanh(1))


# 9. EXPONENTIAL FUNCTIONS

print("Exponential:", math.exp(2))
print("Expm1:", math.expm1(2))


# 10. SPECIAL FUNCTIONS

print("Gamma:", math.gamma(5))
print("LGamma:", math.lgamma(5))
print("Error Function:", math.erf(1))
print("Complementary Error:", math.erfc(1))


# 11. PRODUCT AND SUM FUNCTIONS

print("Product:", math.prod([2, 3, 4]))
print("Sum:", math.fsum([1.2, 2.3, 3.4]))


# 12. CHECKING FUNCTIONS

print("Is Infinite:", math.isinf(float('inf')))
print("Is NaN:", math.isnan(float('nan')))
print("Is Finite:", math.isfinite(100))


# 13. CONSTANTS

print("Pi:", math.pi)
print("Euler Number:", math.e)
print("Tau:", math.tau)
print("Infinity:", math.inf)
print("Not a Number:", math.nan)


# 14. DISTANCE AND HYPOTENUSE

print("Hypotenuse:", math.hypot(3, 4))


# 15. MODULUS AND REMAINDER

print("Fmod:", math.fmod(10, 3))
print("Remainder:", math.remainder(10, 3))


# 16. FREXP AND LDEXP

print("Frexp:", math.frexp(8))
print("Ldexp:", math.ldexp(0.5, 4))


# 17. COPYSIGN

print("Copy Sign:", math.copysign(5, -1))


# 18. COMBINATIONS AND PERMUTATIONS

print("Combination:", math.comb(5, 2))
print("Permutation:", math.perm(5, 2))


# 19. NEXT AFTER AND ULP

print("Next After:", math.nextafter(1.0, 2.0))
print("ULP:", math.ulp(1.0))


# 20. IS CLOSE

print("Is Close:", math.isclose(10.0, 10.01, rel_tol=0.01))


# ==========================================
# END OF MATH MODULE
# ==========================================
