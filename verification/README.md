# Reproduce the finite checks

Run from the repository root with Python 3.10 or newer. The script uses the standard library.

```bash
python3 verification/check_readout.py
```

| Check | What it verifies |
|---|---|
| Compressor | Applies the CNOTs and controlled rotations to small state vectors. Checks the signal on every basis input, averages phase-twirl branches for inputs with transverse coherence, and checks parity of two independently compressed outputs. |
| Native CNOT faults | Enumerates independent target-bit faults after native CNOTs. Checks that the fanout reduces the effective input polarization by the predicted factor while the reversed CNOTs used in the controlled rotations and parity leave the moments unchanged. |
| Detector reports | Enumerates the private output flips and binary detector outcomes. Checks offset cancellation and both moments of the two-report CNOT experiment. |
| Walsh tail | Uses paired state and gain values with identical gain-weighted polarization. Checks exact cancellation of the degree-one coefficient, the remaining polynomial contribution, and its finite norm bound. |
| Inversion | Exercises both pilot regimes, three gains, both polarization signs, and the maximally mixed case. Adds signed perturbations directly to the population moments and checks the resulting polarization error. |

The checks cover finite instances in floating point. The [scientific account](../science/README.md) gives the guarantees for arbitrary admissible block widths, adaptive measurements, and statistical sampling.

## drifting-detector

[Proof](../science/drifting-detector.md) · [Script](check_drifting_detector.py)

Two diagonal signs per call, polarization one quarter. The direct or parity setting and the output flip are private until after each report. Enumerate all settings, inputs, flips and reports as rational probabilities, with the next gain and offset chosen from the public history. Check both second-report scores exactly. Also exercise a cancellation offset on each revealed setting and both input signs.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_drifting_detector.py
```

Expected output follows.

```text
gain 431/768 second scores 431/3072 431/12288
```

Finite drift tree. It tests the conditional mean identity and the visible-setting obstruction. Uniform concentration for arbitrary histories is an analytic step.

## A sharp gain threshold for public controls

[Proof](../science/visible-controls.md)

Run `python3 verification/check_visible_controls.py` from the repository root using Python 3.10 or later. The test builds balanced reversible decision functions by explicit binomial counts and checks separation of the two detector response intervals. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
