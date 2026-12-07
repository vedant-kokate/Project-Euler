# Project Euler

<a href="https://vedantkokate.me/projects/project-euler/"><img src="https://projecteuler.net/profile/vedantk07.png" alt="Project Euler profile badge for vedantk07" align="right"></a>

These are my Python solutions to [Project Euler](https://projecteuler.net), a set of problems where pure maths isn't enough and brute force is too slow. A good solution usually needs both.

I started in August 2020. As of December 2026 I've solved **260 of the 1,022 problems (25.4%)**, which puts me at Level 10 and in the top 0.2% of solvers. The hardest problem I've solved is [761](https://projecteuler.net/problem=761), at difficulty level 40.

> [!WARNING]
> **Spoilers.** If you're working on a problem yourself, solve it before you open its file.

## Progress

![Map of Project Euler problems 1 to 900. Coloured squares are the ones I've solved.](assets/progress-map.webp)

Problems 1 to 900. Coloured squares are the ones I've solved. I have solved every problem from 1 to 100. After that my solves are scattered, because I pick problems that look interesting rather than going in order.

| Solved | Completion | Level | Mean difficulty | Hardest solved |
| --- | --- | --- | --- | --- |
| 260 / 1,022 | 25.4% | 10 (Dodecahedron) | 7.17 | 40 (problem 761) |

## The hardest ones in this repo

Project Euler rates each problem's difficulty on a scale from 0 to 100. These are the hardest problems I've solved that have a solution in this repo, with how each one works.

| Problem | Difficulty | How it works |
| --- | --- | --- |
| [328 · Lowest-cost Search](301-400/328.py) | 36 | Dynamic programming over the length of the range. The cost of searching each tail of the range is computed once in advance. That way each step only tries a few starting guesses, spaced by powers of two, instead of every possible guess. |
| [460 · An Ant on the Move](401-500/460.py) | 33 | Dynamic programming over height. For a step between two heights, the best horizontal distance comes from setting a derivative to zero. The code only tries the two whole numbers either side of that value. |
| [252 · Convex Holes](201-300/252.py) | 32 | For each directed edge between two of the 500 points, a bitmask records which points lie to its left. A triangle is empty if the three masks for its edges, ANDed together, give 0. Dynamic programming then joins empty triangles, fanning out from the lowest point, into the largest convex polygon with no point inside. |
| [298 · Selective Amnesia](201-300/298.py) | 32 | It tracks both players' memories as one state. The numbers in each state are relabelled to a standard form, so equivalent states merge and the state space becomes small. Dynamic programming then follows how the score difference is distributed over 50 turns. |
| [264 · Triangle Centres](201-300/264.py) | 31 | All three corners lie on a circle centred at the origin and add up to the point (5, 0). The code finds the whole-number points on each circle, then checks every candidate triangle against a series of independent checks before counting it. |
| [392 · Enmeshed Unit Circle](301-400/392.py) | 30 | Once the first grid line is chosen, each following line is fixed by an optimality condition. So the code binary-searches the first line until the last one lands exactly at x = 1. It uses `Decimal` for precision. |
| [262 · Mountain Range](201-300/262.py) | 28 | Numerical geometry. It finds the lowest height you have to climb to, then searches for tangent lines from the start and the end that just touch that height's contour. |
| [239 · Twenty-two Foolish Primes](201-300/239.py) | 25 | Counts derangements with the recurrence d(n) = (n−1)(d(n−1) + d(n−2)), then combines them with binomial coefficients. |
| [232 · The Race](201-300/232.py) | 24 | A recursive probability calculation that remembers results it has already computed. In each position it picks the T that gives the best chance of winning. The case where a turn changes nothing is solved algebraically, which is where the 2^T + 1 in the formula comes from. |
| [152 · Sums of Square Reciprocals](101-200/152.py) | 21 | First it narrows the possible denominators down to a set no larger than 80. Then it multiplies through by their least common multiple so everything is a whole number, and uses meet-in-the-middle: every sum of one half is stored in a `Counter` and looked up while searching the other half. |
| [306 · Paper-strip Game](301-400/306.py) | 21 | Uses Sprague–Grundy values (computed with mex) to find the losing positions. After the first few, they repeat with period 34, so the rest are extrapolated instead of computed. |

Some others I like:

- **[208 · Robot Walks](201-300/208/208.py).** A short dynamic-programming solution that remembers each position, the number of moves left and the direction it's facing. I wrote it up, with the geometry worked out on paper, in [this blog post](https://vedantkokate.me/blog/project-euler-208/).
- **[485 · Maximum Number of Divisors](401-500/485.py).** A smallest-prime-factor sieve up to 10⁸, stored in compact `array('H')` arrays so it fits in memory. A sliding window then finds the largest divisor count in each range.
- **[265 · Binary Circles](201-300/265.py).** A depth-first search that builds de Bruijn sequences one bit at a time.
- **[101 · Optimum Polynomial](101-200/101.py).** Fits polynomials of increasing degree by solving a Vandermonde system with NumPy.

## What's in the repo

Solutions are grouped by hundreds: `001-100/`, `101-200/` and so on, up to `801-900/`.

| Path | What it is |
| --- | --- |
| `101-200/152.py` | The solution to problem 152. Most solutions print the answer and how long they took. |
| `001-100/59/` | A problem whose solution needs an input file has its own folder: 59, 67, 79, 81, 82, 89, 99 and 345. Problems 1, 2, 3 and 6 also have a JavaScript version. `101-200/176/`, `201-300/208/` and `301-400/313/` have photos of the working on paper. |
| `euler.py` | Shared helpers: integer square root, a Sieve of Eratosthenes, primality tests, `next_permutation`, and Pythagorean triple generation. The first few are adapted from [Nayuki's `eulerlib`](https://github.com/nayuki/Project-Euler-solutions). |
| `501-600/518.ipynb` | Notebook I used to explore problem 518 |

This repo has 194 of my 260 solutions. The rest, including problem 761, aren't committed yet.

The code is a record of how I worked through each problem, so expect leftover experiments and commented-out attempts. It isn't a tidy library.

## Running a solution

```sh
PYTHONPATH=. python3 201-300/252.py
```

Run solutions from the repo root with `PYTHONPATH=.`, because 36 of them `import euler`, which lives at the root. A few use NumPy. `001-100/13.py` and `301-400/306.py` read their input from stdin.

## More

My [Project Euler page](https://vedantkokate.me/projects/project-euler/) has charts of how many problems I've solved each month and at each difficulty level.
