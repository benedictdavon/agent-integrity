# Research and ML integrity checks

Apply only relevant checks. Establish the intended experimental contract before comparing results. Keep exploration distinct from confirmatory evaluation; negative results are valid outcomes.

## Data and preprocessing
- Verify actual dataset/version, sample counts, filtering, labels, units, missing values, split membership and preprocessing fit scope. Check for leakage through time, subject, duplicates, labels, caches, normalization or preprocessing across splits.
- Inspect realized sampling distributions (classes, resolutions, subjects, lengths or other important strata), not just sampler configuration. Verify masks, padding, shuffling, augmentation and batching actually reach the model.
- Preserve frozen splits and held-out data. Do not tune against a designated final test set or silently drop inconvenient observations. Label synthetic or proxy data as such.

## Model and training
- Compare the actual instantiated architecture, tensor shapes, parameter counts, trainable flags, optimizer parameter groups and forward path to the requested design. Verify that intended components are connected and updated; detect unintended detaches, freezing, no-grad contexts or ignored conditioning.
- Use disposable state for a diagnostic step, or restore model, optimizer and randomness afterward. Where applicable run one real batch: finite outputs/loss, backward pass, expected gradient presence and magnitude, optimizer step and representative parameter delta. Zero gradients may be legitimate; inspect intended behavior rather than requiring all gradients nonzero.
- Check train/eval mode, objective and reduction, masks, weighting, LR schedule, accumulation, precision, checkpoint/resume state, seeds and effective configuration. Inspect actual runtime values rather than comments alone.
- For costly training, run a small representative smoke experiment within budget. Check throughput/memory and obvious learning or overfit sanity where appropriate. Never claim convergence from a smoke test; do not launch full training without authorization if its cost exceeds scope.
- Inspect repeated work, cache invalidation and per-step preprocessing where relevant. Caching may be invalid for trainable or augmented inputs; verify semantics before optimizing.

## Metrics and scientific claims
- Preserve baseline, metric definitions, units, direction, thresholds, denominators and comparison conditions. Recompute important metrics from real predictions and ground truth, preferably through a separate evaluator.
- Check alignment, aggregation, masking, class imbalance, temporal causality and edge cases. For signal processing, check sample rates, units, time alignment, boundary conditions and look-ahead.
- Record reproducibility essentials: code revision/diff, effective config, data/split identifiers, seeds, environment, commands, outputs and limitations. Use existing experiment tracking rather than creating unnecessary infrastructure.
- Compare like-for-like budgets, datasets, hardware and evaluation protocols. Use repeated seeds and uncertainty estimates when making claims requiring them. Do not selectively report best runs as representative or imply statistical significance without analysis.
- Verify every material claim against actual evidence. Distinguish measured results, estimates, hypotheses and future plans. Preserve unfavorable results and disclose incomplete runs.

## Failure examples
- Requested trainable conditioning is frozen: inspect flags, optimizer membership and parameter updates, not merely the architecture diagram.
- High-resolution samples disappear: inspect realized data-loader distribution and filter paths.
- Training becomes expensive: profile actual repeated operations, then optimize without altering semantics.
- An improvement appears only after a metric change: evaluate both baseline and candidate with the original frozen metric before making a claim.
- Validation accuracy rises suspiciously: inspect split construction and fit scope for leakage before celebrating the score.
