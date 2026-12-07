# 176 · Right-angled Triangles that Share a Cathetus

My working on paper for [problem 176](https://projecteuler.net/problem=176). The answer comes straight from this working, so [176.py](176.py) only prints it.

![Handwritten working: counting right-angled triangles with a given leg, and building the smallest one with 47547 triangles](working.jpg)

## Counting triangles with leg a

a² + b² = c² gives a² = c² − b² = (c + b)(c − b). Write a² = e × d with e = c + b and d = c − b. Each pair with e > d gives one triangle.

**When a is odd**, e and d are both odd. If a² = p₁^c₁ × p₂^c₂ × …, then a² has (c₁ + 1)(c₂ + 1)… divisors. One of the pairs is a × a, which gives no triangle. So there are (count − 1) / 2 triangles.

**When a is even**, e and d must both be even. So find the pairs for a² / 4 and multiply each by 2. That gives (count(a² / 4) − 1) / 2 triangles.

## The smallest a with 47547 triangles

The count has to be 47547 × 2 + 1 = 95095 = 5 × 7 × 11 × 13 × 19. Keeping these as separate factors gives a smaller number than combining them.

So the exponents in a² are 4, 6, 10, 12 and 18, and the exponents in a are half of those: 2, 3, 5, 6 and 9. The largest exponents go on the smallest primes.

For the prime 2, the count uses a² / 4. If a has 2^k, then a² / 4 has 2^(2k − 2), so 2k − 1 = 19 and k = 10. That's why 2 gets the exponent 10, not 9:

a = 2¹⁰ × 3⁶ × 5⁵ × 7³ × 11² = 96818198400000
