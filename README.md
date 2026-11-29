# Vibration Trend Classification

Entry for the make.fun bounty **u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08** ("Vibration Trend Classification and Onset Estimation").

[![make.fun · u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![Rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/mgigin/makefun-vibration-trend-classification-8b5c2a08/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![Reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/mgigin/makefun-vibration-trend-classification-8b5c2a08/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

## What it is

A compact Python 3.13 (stdlib only) classifier that reads one vibration
series per test case and reports the trend label plus the onset time:

- `sustained_rise` — baseline keeps rising through the end
- `step_stable` — moves to a persistent higher plateau
- `spike_recovery` — multi-reading, multi-day elevation that recovers
- `no_change` — baseline essentially unchanged
- `insufficient_data` — too few active readings, too short an active span,
  or a clear departure only at the very end (rules A / B / C)

## How it works

1. **Floor removal.** Inactive periods log very low "floor" readings.
   A narrow-window (10 readings each side) 85th-percentile reference
   (mean of the before/after windows, so a steep step does not masquerade
   as floor) flags readings far below the local active level; a second
   pass extends the floor to every reading near the detected floor level.
2. **Insufficient-data rules.** Fewer than 15 active readings (A), or an
   active span under 14 days (B), or a 2–5 reading elevated tail whose
   midpoint is under 7 days from the last active reading (C).
3. **Binned trend.** The active series is binned into equal-time bins
   (median per bin). The first bin that stays above a noise-adaptive
   threshold (scaled to the change size) marks the departure; a
   low-threshold refine walks back to the true onset.
4. **Classification.** A clear peak with the late level fallen back is a
   spike; a late level still climbing is a rise; otherwise a step. A
   dedicated fallback catches short spikes that never sustain a bin.

## How it runs

```sh
python3 main.py
```

The harness sets `MAKEFUN_INPUT_DIR` (defaults to `/input`) and
`MAKEFUN_OUTPUT_DIR` (defaults to `/output`). For every `<id>.in` it
writes `<id>.out` — a single JSON line `{"label": ..., "onset_time": ...}` —
into the output directory. Runs in ~0.1 s for a 30,000-reading case
(limit 1.2 s). Deterministic: two runs write identical bytes.

## Verification

- 8/8 dev examples pass the reference checker
  (`examples/reference/checker/main.ts`).
- Stress-tested on synthetic series covering all five labels, rules
  A/B/C, floor stretches (contiguous and interleaved), gaps, restart
  transients, glitches, and daily/weekly cycles.
