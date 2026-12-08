
# ==========================================
# PYTHON RANDOM MODULE
# ==========================================

import random

# 1. RANDOM NUMBER (0.0 to 1.0)
print("Random Number:", random.random())


# 2. RANDINT()
# Generates random integer between given numbers (inclusive)
print("Random Integer:", random.randint(1, 10))


# 3. RANDRANGE()
# Generates random number from a range
print("Randrange:", random.randrange(1, 20, 2))


# 4. UNIFORM()
# Generates random floating-point number
print("Uniform:", random.uniform(1, 10))


# 5. CHOICE()
# Selects one random element from a list
names = ["Abhi", "Rahul", "Amit", "Rohit"]
print("Random Choice:", random.choice(names))


# 6. CHOICES()
# Selects multiple random elements (with replacement)
print("Random Choices:", random.choices(names, k=3))


# 7. SAMPLE()
# Selects unique random elements (without replacement)
print("Random Sample:", random.sample(names, k=2))


# 8. SHUFFLE()
# Changes the order of list elements randomly
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Shuffled List:", numbers)


# 9. SEED()
# Sets the starting point for random generation
random.seed(10)
print("Seed:", random.randint(1, 100))


# 10. GETRAND BITS()
# Generates random bits
print("Random Bits:", random.getrandbits(8))


# 11. GAUSS()
# Generates random number using Gaussian distribution
print("Gaussian:", random.gauss(10, 2))


# 12. NORMALVARIATE()
# Generates random number using normal distribution
print("Normal Variate:", random.normalvariate(10, 2))


# 13. EXPONENTIALVARIATE()
# Generates random number using exponential distribution
print("Exponential:", random.expovariate(1.5))


# 14. BETAVARIATE()
print("Beta:", random.betavariate(2, 5))


# 15. GAMMAVARIATE()
print("Gamma:", random.gammavariate(2, 3))


# 16. LOGNORMVARIATE()
print("Log Normal:", random.lognormvariate(0, 1))


# 17. VONMISESVARIATE()
print("Von Mises:", random.vonmisesvariate(0, 1))


# 18. TRIANGULAR()
print("Triangular:", random.triangular(1, 10, 5))


# ==========================================
# END OF RANDOM MODULE
# ==========================================
