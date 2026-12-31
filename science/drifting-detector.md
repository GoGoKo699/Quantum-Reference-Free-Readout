# When the detector can see the circuit choice

[Overview](../README.md) · [Starting result](minimax.md) · [Finite check](../verification/check_drifting_detector.py)

Use the [one-report model](model.md) with 0 < b_min < 1. A block choice, current input and fresh coins can be kept private until a report has been produced. The affine response on a sign x has mean a+b x, with b ≥ b_min and |a|+b ≤ 1. The detector may use every previous public setting and outcome, and private randomness, to choose a new admissible pair before each fresh setting. It cannot see the current ideal sign before fixing the response law. Copies are independent. This is a classical drift model, without a coherent environment holding source systems.

For K ≥ 2 and fixed confidence the [stationary cost](minimax.md) still holds, of order max(ε⁻²,ε⁻⁴/K). The lower bound restricts to stationary detectors. Here is why even order-one drift leaves the upper bound intact.

## Make the two moments use the same effective gain

Apply the existing private output flip to every call. Pilot scores have conditional means bᵢz and bounded increments. A pilot average therefore estimates b̄z with the original accuracy by martingale concentration, with b̄ the realized average gain. The width choice needs only b_min ≤ b̄ ≤ 1. It never requires the pilot gain to equal the later gain.

In the main run fix the pilot-selected compressor. For each block privately choose with equal probability between the two [moment circuits](minimax.md), padding the shorter one with ignored copies to the same length. Record twice the flip-corrected score in its chosen coordinate and zero in the other. The conditional mean vector is bᵢ times (f,f²), where f is the compressor response. This also works with direct and parity reports using two copies for small K. The difference from the predictable sum is a bounded martingale. Thus the two means concentrate about (b̄ f,b̄ f²) with the **same** realized average gain, even when the gain depends on earlier coins. The [uniform inversion](minimax.md) applies pathwise on the concentration event. Padding and randomization change costs by constants. Revealing the setting after each report is allowed.

## If the detector knows the whole setting

Now disclose the full unitary, measured position and current coins, including the final flip, before the detector fixes its affine law. Consider diagonal inputs of polarizations ±c/√K. For any k ≤ K, the absolute ideal report mean is at most

    √((1+c²/K)^k − 1) ≤ √(exp(c²)−1).

The measured observable is traceless with norm one. This bound follows by Cauchy–Schwarz against the uniform distribution of the diagonal strings, whose likelihood ratio has second moment (1+c²/K)^k. Choose c positive and small enough that b_min times the bound is at most 1−b_min. In either world the detector can choose b = b_min and a equal to minus b times that setting's ideal mean. Every report is a fair coin after averaging its current input, for any adaptive strategy. Hence no number of copies gives uniform absolute error below c/√K at confidence above one half.

This is a lower bound on the accuracy floor, not a matching upper bound for arbitrary visible controls. If b_min ≤ 1/2 the same cancellation works at every polarization, so even a constant error can persist. The timing of private control is a physical resource.
