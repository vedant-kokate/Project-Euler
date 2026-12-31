# 351 · Hexagonal Orchards

How I got to the solution of [problem 351](https://projecteuler.net/problem=351). The code is in [351.py](351.py).

Stand at the centre of a hexagon made of a triangular grid of points, with n rings around you. A point is hidden if another point sits exactly on the line between you and it. H(n) is the number of hidden points, and the real question has n = 10⁸.

## One slice is enough

Ring 1 has 6 points and nothing in front of them, so none are hidden. Ring 2 has 12, and the 6 corners are hidden behind ring 1.

The hexagon is the same slice repeated 6 times, so I only looked at one. In it, (k, j) means k steps out towards a corner, then j steps along the side:

```
             (1,0)
          (2,0) (2,1)
       (3,0) (3,1) (3,2)
    (4,0) (4,1) (4,2) (4,3)
```

(4, 2) is hidden because (2, 1) is on the same line, only closer. For ring 6 I first picked (6, 0), (6, 2) and (6, 4), and missed (6, 3), which is hidden behind (2, 1) as well. It isn't about being even. The rule is:

**(k, j) is hidden when k and j share a factor bigger than 1**

## The wrong sequence

I wanted the number of visible points in each ring, so I could look the list up on OEIS. It gave me [A062968](https://oeis.org/A062968), which is n + 1 minus the number of divisors of n. That had nothing to do with hexagons.

The mistake was in my code. I was checking whether j divides k, not whether they share a factor. 4 doesn't divide 6, but both are even, so (6, 4) is hidden and I was missing it.

With `gcd` in there instead, the list became

1, 1, 2, 2, 4, 2, 6, 4, 6, 4, ...

and that one is [A000010](https://oeis.org/A000010), Euler's totient function φ. H(5), H(10) and H(1000) all matched the problem. But this checks every single point, and for 10⁸ rings that's hopeless.

## I only need the total

I don't need φ for each ring, only the sum. Call E(n) the number of visible points in rings 1 to n of one slice. A slice has n(n + 1)/2 points, so

**H(n) = 6 × (n(n + 1)/2 − E(n))**

There is a formula for the size of E(n), about 3n²/π², but it's an estimate and I needed the exact number.

This part confused me for a while. What made it click was going through n = 10 by hand and grouping the points by their gcd. Take the points with gcd 2 and halve both numbers. What's left has gcd 1, and k is now at most 5. So those are just the visible points in rings 1 to 5, which is E(5). In the same way, gcd 3 gives E(3), and gcd d gives E(n // d).

So I never have to look at a gcd again. Start with all the points and take away the hidden groups:

**E(n) = n(n + 1)/2 − [E(n//2) + E(n//3) + ... + E(n//n)]**

For 10 that is 55 − (10 + 4 + 2 + 2 + 5) = 32, and 6 × (55 − 32) = 138, which is H(10).

## Making it run

Each E is built from smaller ones, so it's a DP: store every value and never compute it twice.

The other saving is that the loop can stop at n/2. Every gcd above that has exactly one point, so all of them together are n − n//2, subtracted once.

My first version of `E` returned nothing, and had `ans - E(n//i)` where it needed `ans -= E(n//i)`. With that fixed, it gave 30, 138 and 1177848 for n = 5, 10 and 1000, all matching the problem.

The full run takes about 35 seconds. It could be a lot faster, because many values of n // i below n/2 repeat too and could be subtracted together, but this was enough.
