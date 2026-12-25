# 761 · Runner and Swimmer

Notes for [problem 761](https://projecteuler.net/problem=761), including the ideas that didn't work.

A swimmer is in the middle of a pool and swims at speed 1. A runner on the edge can't swim, but runs much faster. The swimmer escapes by reaching the edge before the runner gets there. How fast must the runner be to always stop them?

| Pool | Critical speed | Code |
| --- | --- | --- |
| Circle | 4.60333885 | [circle.py](circle.py) |
| Square | 5.78859314 | [square.py](square.py) |
| Hexagon | **5.05505046** | [hexagon.py](hexagon.py) |

The problem gives the circle and square values. The hexagon is the question.

In every drawing below, the centre is `(0, 0)`, the runner is at the bottom and the swimmer has moved up to `(0, p)`. "Clockwise" means the runner goes up the left side first.

## The main idea: go straight up, then dash

The swimmer swims straight up, away from the runner. The real question is **why the runner stays where they are** while this happens.

Say the swimmer is at the centre and the runner is at the bottom.

1. **The swimmer goes left** by a tiny `delta`. The runner goes left too, because that's now the shorter way to where the swimmer is heading.
2. **The swimmer turns and goes right.** Now the runner has two options:
   - **Keep going left.** They have to run the long way round to reach the right side. The swimmer keeps going right and gets there first.
   - **Turn back.** This is the better option, so they take it. When the swimmer is back in the middle, the runner is back at the bottom.

So after going left and right, both are where they started. Starting to the right is the same, mirrored.

Now add a tiny bit of up to each move. The runner still has to turn back every time, so they end up at the same spot, but the swimmer is a little higher.

`delta` can be as small as we like, so the left and right moves shrink to nothing and only the up is left. The swimmer can just go straight up, and the runner stays at the bottom.

This works for as long as the threat is real, meaning that the dash would beat the runner whichever way they went.

## Circle

**Dead end: comparing only the swimmer's distances.** From `(0, p)` the swimmer can go up, which is `1 - p`, or right, which is `sqrt(1 - p²)`. The first idea was that the special point is where these are equal, and that the runner's distance doesn't matter. A binary search for that point went straight back to `p = 0` and gave a speed of 3.14.

**Why it failed.** It's a race, so what matters is a ratio:

```
speed needed = runner's distance / swimmer's distance
```

Going up, the runner covers `pi`. Going right, they cover `pi` plus a bit more, from the top of the circle down to where the swimmer lands. That bit is `acos(p)`.

**What worked.** The speed needed for going right is

```
(pi + acos(p)) / sqrt(1 - p²)
```

It starts at 4.712 when `p = 0`, falls to its lowest point at `p = 0.2172`, then rises. The lowest point is the answer, 4.60333885. So the guess that there was a minimum somewhere on the y axis was right.

**A nice detail:** at the lowest point, `p = 1 / speed`. A circle of radius `1/v` is the largest one on which the swimmer can stay exactly opposite the runner.

## Square

**Tilt the dash.** The swimmer shouldn't swim straight at a wall. From the centre, landing 0.1 to the side costs the swimmer only 0.005 more, but costs the runner a full 0.1 more. So aim a little to the side, in the direction the runner is running.

The circle does this too, but it's hidden: the edge curves, so it is already slanted where the swimmer lands.

**A confusion on the way.** We first pictured the swimmer zigzagging left and right to gain height. But if both dashes are tilted downwards, wouldn't that move the swimmer down instead of up? The answer is that the swimmer never swims those dashes while climbing. They go straight up, and the dashes only have to be possible. The tilted line is used once, at the end, when the runner commits.

**What worked.** With the runner at the middle of the bottom side, there are two dashes to compare:

- **Side wall:** gets worse for the swimmer as `p` goes up.
- **Top wall:** gets better as `p` goes up.

| p | Side wall | Top wall |
| --- | --- | --- |
| 0.2 | 5.886 | 5.099 |
| **0.2984** | **5.7886** | **5.7886** |
| 0.4 | 5.689 | 6.741 |

One search finds the best tilt for each wall. A second search finds the `p` where the walls are equally good. That's the runner's best hope, and it gives 5.78859314.

This is the "up and right are equal" idea that failed for the circle. It works here once ratios are compared instead of distances.

## Hexagon

**Dead end 1: the top wall and one slanted wall.** Copying the square, with the runner at the middle of the bottom side, we first planned to compare the top wall with one slanted wall. Using the lower slanted wall, that gives 4.942. It's too low because it ignores the upper slanted wall, which is a better dash than the top.

**Dead end 2: assuming the runner stays at the middle of a side.** Comparing the two slanted walls gives 5.09508938. That still isn't the answer, because the runner has a better place to stand.

**What worked: the runner at a corner.** Turn the hexagon so that one corner is on top and the runner is at the bottom one. With side 1:

| Wall | Runner | Swimmer |
| --- | --- | --- |
| slanted, just past the top corner | `3.5 - p/2` | `(√3/2)(1 - p)` |
| vertical, at the side | `4.5 - p` | `√3/2` |

With the best tilt added, these are equal at `p = 0.2087`, which gives **5.05505046**.

### Why a corner here, but not in the square?

At first this looked like it was just how the numbers came out. There is a pattern, though: **the runner wants the swimmer to have flat walls directly to the left and right, not corners.**

If there's a corner beside the swimmer, they can pick the wall on its far side. From the centre the swim is the same length, but the runner has half a side more to run.

- **Square:** the walls are at the sides when the runner is at the middle of a side.
- **Hexagon:** the walls are at the sides when the runner is at a corner.

| Runner waits at | Square | Hexagon |
| --- | --- | --- |
| middle of a side | **5.789** | 5.095 |
| corner | 5.914 | **5.055** |

The same calculation for every even number of sides from 4 to 24 followed this pattern. (The first version of that test was wrong: it allowed dashes to walls right beside the runner, and didn't even give the known square answer.)

### Does the swimmer force the runner to the corner?

This took the longest to get straight. **No.** The swimmer only has to beat them wherever they stand:

| Runner speed | Stays at the middle | Walks to a corner |
| --- | --- | --- |
| 5.00 | swimmer wins | swimmer wins |
| 5.07 | swimmer wins | runner is safe |
| 5.10 | runner is safe | runner is safe |

At 5.07, a runner who stays at the middle loses, so a smart one walks to the corner. To escape whatever they do, the swimmer needs the smaller number, 5.055.

### How the swimmer follows them to the corner line

Draw a small copy of the hexagon, `1/v` the size. One lap of it is `v` times shorter than the runner's lap, so the swimmer can go round it and always stay exactly opposite the runner.

This also answers a question we checked at the end. The runner is at the middle and the swimmer has climbed the middle line. If the swimmer goes right while the runner goes left, do they reach the corner line and the corner together? **Yes, if the swimmer turns at height `(√3/2) / v`.** The runner covers half a side, and the swimmer covers half a side of the small copy.

The full route against a runner just slower than 5.055 who stops at the corner:

1. Climb to 0.1713 on the middle line.
2. Go right as the runner goes left. Meet the corner line at `1/v = 0.1978`, just as they reach the corner.
3. Now "up" means along the corner line. Swim straight along it from 0.1978 to 0.2087. The side wall is still a threat here, so the runner is held.
4. At 0.2087 the slanted wall beats them too. Dash.

If the runner doesn't stop at the corner, skip the climb and dash straight away.

## What isn't proved

We only calculated the runner waiting at the middle of a side or at a corner. We didn't prove that no spot in between is better for them. The method does give the known square answer.
