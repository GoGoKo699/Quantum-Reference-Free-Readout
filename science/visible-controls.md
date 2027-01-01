# A sharp gain threshold for public controls

Keep the [fully visible controls](drifting-detector.md) and one report after a unitary on at most K fresh copies, without a pure auxiliary target. Let b be the lower gain bound, fixed strictly between zero and one. At any fixed confidence greater than one half, take the infimum uniform absolute error over all finite copy budgets.

* For b ≤ 2/3 this floor is at least 1/2 for every K.
* For b > 2/3 the floor is of order K to power −1/2. A deterministic collection of O(√K log K) blocks suffices for the upper order at fixed confidence.

This is an accuracy result with unrestricted circuit synthesis. The [private setting protocol](drifting-detector.md) operates under different timing assumptions.

## An indistinguishable pair

Compare the maximally mixed state to the positive eigenstate of the desired Pauli. Every possible setting yields ideal mean zero on the mixed state because the measured observable is traceless. Let its ideal mean on the pure state be u. Gain b and offsets bu/2 and −bu/2 respectively produce identical reports when b/2 ≤ 1−b. This works conditionally on any history and current public coins. For b above this threshold the [weak opposite polarizations](drifting-detector.md) still give the inverse square-root lower bound.

## A balanced threshold without clean bits

Use odd k equal to K or K−1, rotating into the desired basis. For a computational string let x be its empirical mean of ±1. Its distribution on the diagonal depends only on the desired expectation z. For a positive threshold t give every string with x ≥ t sign + and every string with x ≤ −t sign −. Within each remaining type class split signs as evenly as possible, assigning opposite signs to complementary strings. There are equally many outputs of each sign, so a permutation of the full basis writes that sign into the first bit. The complete permutation may be known to the detector.

Every remaining class has multiplicity at least k, since t ≤ 1 excludes the two constant strings. Thus its conditional mean has magnitude at most 1/k. This suppression of the middle is important. Assigning an entire half of the middle interval a common sign could confuse a large negative polarization with a positive one.

Choose a constant C sufficiently large and h = C/√k. If z ≤ t−h the ideal mean is at most exp(−C²/2)+1/k by Hoeffding. If z ≥ t+h it is at least 1−2 exp(−C²/2). For large k call the common tolerance ε. In the low case the conditional reported mean is at most 1−b+bε. In the high case it is at least 2b−1−bε. The gap is positive precisely for sufficiently small ε when 3b > 2. The bounds optimize the affine law separately on every public setting.

## Recover the signed expectation

Test t = h, 2h, … up to one and repeat the construction with the opposite measured Pauli. For each test average a sufficiently large constant times ln(k/failure probability) independent-input reports, classifying at the midpoint of the gap. Bounded martingale differences give simultaneous correct decisions outside all ambiguity intervals by a union bound, allowing adaptive detector parameters. Let each direction's estimate be the largest passing threshold, or zero if none passes. It differs from the corresponding positive part by at most 2h. Subtract the two estimates. This proves the rate, with trivial estimates at bounded K. A gain known to equal one lies outside the theorem, since then a direct unbiased report works.

## Check the example

Run `python3 verification/check_visible_controls.py` from the repository root using Python 3.10 or later. The test builds balanced reversible decision functions by explicit binomial counts and checks separation of the two detector response intervals. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/WORKED_EXAMPLES.md#visible-controls) · [Code](../verification/check_visible_controls.py)
