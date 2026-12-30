# 397 · Triangle on Parabola

How I got to the solution of [problem 397](https://projecteuler.net/problem=397). The code is in [397.py](397.py).

Take the parabola y = x²/k and pick three points A, B and C on it, with whole-number x values a < b < c between −X and X. How many of these triangles have at least one 45° angle, over every k from 1 to K? The real question has K = 10⁶ and X = 10⁹, so trying every triangle is out.

## Pages of algebra

I started by playing with the parabola in Desmos, and soon realized this one is mostly algebra. I filled pages with it, and a lot of it was wrong, often for reasons as silly as a flipped sign. What follows is the cleaned-up version, not those pages.

The first nice thing is that the slope of a side is very simple. For AB it's (a + b)/k, and for AC it's (a + c)/k. I called the two sums p and q:

p = a + b, q = a + c

Putting those slopes into the tan formula, with 45° at A, gives

k² − (q − p)k + pq = 0

That looks like a quadratic in k, so down the rabbit hole I went. It's the wrong way round, though. I'm going through every k anyway, so k is the one thing I already know. What I need is p and q.

So I kept trying other things with the same equation, and it turned out that it factors:

**(k − p)(k + q) = 2k²**

This didn't solve the problem, but it made it feel solvable. For each k, I need two numbers d and e that multiply to 2k². Each pair gives p = k − d and q = e − k. I wasn't sure yet how to get from p and q to a, b and c, but there had to be something there.

## A million values of k

First I had to find d and e quickly. For k = 10⁶, 2k² is 2 × 10¹², and checking every number up to that, for a million different k, would take forever.

This is where I remembered a trick I had seen before: don't search for the divisors, build them from the prime factors. And there's no need to factor 2k² itself, only the much smaller k.

One sieve up to 10⁶ stores the smallest prime factor of every number. To factor k, look up its smallest prime, divide, and repeat. For 84 that goes 2, 2, 3, 7. Squaring k doubles every exponent, and the extra 2 adds one more:

84 = 2² × 3 × 7, so 2 × 84² = 2⁵ × 3² × 7²

Every way of choosing the exponents gives one divisor d, and e is 2k²/d. Over all k up to 10⁶ there are about 10⁸ pairs. That's a lot, but it can be done.

## I don't need a, b and c

Next I tried to work out the actual a, b and c for each p and q. But p and q don't fix the triangle. Pick any a, and the other two follow:

b = p − a, c = q − a

So I don't need to find the triangles at all. I only need the lowest and the highest a, and every whole number between them is one triangle.

This took some struggling, because b and c move the opposite way to a:

- As a goes up, b comes down, and a has to stop before they meet. So the highest a is the largest whole number below p/2.
- As a goes down, c goes up until it hits X. So the lowest a is q − X, or −X if that's larger.

## Too few, then too many

I thought I had the answer. The problem says F(1, 10) = 41, and I got **19**.

I had only counted the triangles with 45° at A. C turned out to be free: flip the parabola left to right and C becomes A, so it's the same count again. B needed its own maths. The steps are the same, but one sign changes, because the slopes of AB and BC are 135° apart when the angle inside the triangle is 45°. With r = b + c, that gives

p = −k − d, r = k + e

and this time I count the range of b instead of a.

Now I got 19 + 19 + 4 = **42**. One too many.

I was overcounting. With k = 1, the triangle a = −1, b = 0, c = 1 has 45° at A and also at C, so it had been counted twice. Any triangle with two 45° angles has 90° as the third, so those are the ones to take back out.

That meant one more round of maths. Two sides are at 90° when their slopes multiply to −1:

- 90° at B: p × r = −k²
- 90° at C: q × r = −k²

I already have p and q, so either one gives me r. With all three sums known there's only one possible a, which is (p + q − r)/2. If r and a are whole numbers and a is inside the range from before, that triangle was counted twice. I subtract 1 for 90° at B. For 90° at C I subtract 2, because its mirror image has 90° at A and was counted twice as well.

That gave **41**. F(10, 100) came out as 12492, which also matches the problem. The full run takes about 3 minutes.
