# 397 · Triangle on Parabola

My notes on [problem 397](https://projecteuler.net/problem=397), including the parts I got wrong. The solution is [397.py](397.py).

Three points A, B, C sit on the parabola y = x²/k, at whole-number x values a < b < c between −X and X. F(K, X) counts the triangles with at least one 45° angle, over every k from 1 to K. The goal is F(10⁶, 10⁹).

## Starting in Desmos

I drew the parabola with three sliders for a, b and c. It helped me see the shape, but moving points around doesn't count anything. Trying every triangle was never going to work with X = 10⁹.

The first useful thing was the slope of a side. The slope of AB is (b² − a²) / k(b − a), which is just **(a + b)/k**. So I named the sums:

- p = a + b (side AB)
- q = a + c (side AC)
- r = b + c (side BC)

## 45° at A

Putting the slopes p/k and q/k into the tan formula, with tan 45° = 1:

k² + pq = k(q − p)

**Mistake 1: a flipped sign.** I first wrote (b − c) where it should be (c − b).

**Mistake 2: treating it as a quadratic in k.** That leads nowhere. It works better with k fixed and p, q as the unknowns, because then it factors:

**(k − p)(k + q) = 2k²**

**Mistake 3: another sign.** I used p − k as the factor instead of k − p.

So every solution comes from a pair d × e = 2k², with p = k − d and q = e − k.

## Getting the divisors fast

My first version tried every number up to 2k². For k = 10⁶ that is 2 × 10¹² steps, for one k.

**Mistake 4: losing half the pairs.** I stopped the loop once the second factor was smaller than the first. But (1, 2) and (2, 1) give different p and q, so both are needed.

What worked was factoring k instead of 2k²:

1. Build a table of the smallest prime factor of every number up to 10⁶.
2. Read off the prime factors of k from the table.
3. Double the exponents for k², and add one more 2.
4. Combine the primes to build every divisor.

I was worried there would be too many divisors. There are only about 100 per k on average, or 101,394,686 pairs in total.

## Counting triangles without listing them

p and q don't fix the triangle, because a is still free: b = p − a and c = q − a. Each allowed a is one triangle, so I only need the range of a.

- **Highest a:** a < b means a < p/2, so high = ⌊(p − 1)/2⌋.
- **Lowest a:** c ≤ X means a ≥ q − X, so low = max(−X, q − X).

This confused me for a while, because I expected c to give the highest a. But when a goes up, b and c go **down**. So a goes up until it meets b, and goes down until c hits X.

For K = 1, X = 10 this gave 19, and the answer should be 41. It wasn't wrong, it was only the triangles with 45° at A.

## 45° at C and B

**C** is the mirror image of A, so I count A twice.

**B** is the same idea with tan = −1, because the angle between the two slopes is 135° when the angle inside the triangle is 45°. The same d and e now give p = −k − d and r = k + e. Here b is the free one:

- low = max(⌊p/2⌋ + 1, r − X)
- high = min(⌊(r − 1)/2⌋, p + X)

## 42, not 41

Now I got 19 + 19 + 4 = **42**, one too many.

The extra one is the triangle (−1, 0, 1). It has 45° at both A and C, so it was counted twice. Any triangle with two 45° angles has a 90° angle as well, so those are the ones to subtract.

For 90° the two slopes multiply to −1:

- **90° at B:** p × r = −k²
- **90° at C:** q × r = −k²

I already have p and q, so this gives r, and then only one a is possible: a = (p + q − r)/2. If r and a are whole numbers and a is between low and high, it was counted twice. I subtract 1 for 90° at B, and 2 for 90° at C, because its mirror image (90° at A) needs removing too.

## Checking

| K | X | Result | Expected |
| --- | --- | --- | --- |
| 1 | 10 | 41 | 41 |
| 10 | 100 | 12492 | 12492 |
