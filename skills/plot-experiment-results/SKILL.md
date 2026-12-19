---
name: plot-experiment-results
description: Plot measured experiment results from saved records. Compare methods, interval totals, parameter sweeps and cumulative completion with explicit units and denominators.
metadata:
  version: "0.1.1"
---

# Plot experiment results

## Select the figure

Read the requested report and its source observations. Check run IDs, units, method
labels, thresholds, deadlines and inclusion rules. Match workloads, seeds and observation
windows before comparing methods. Follow the supplied reference or approved project style.
Ask about unresolved choices that change interpretation. Label illustrative data clearly.
Do not start a new experiment to fill a missing measurement.

## Totals and parameter sweeps

- For cumulative amounts, group successful observations by timestamp. Apply the declared
  boundary rule. State whether the curve stops at first completion or the deadline.
  Preserve any overshoot. Distinguish full-window totals from endpoint values.
- For interval means, count each event once and include observed zero intervals.
  For example, 0, 720, 240 and 480 bytes average 360 bytes per interval.
  Mark an empty observation window unavailable.
- For sweeps, align the parameter and series across panels. Pair outcome and runtime
  observations. Define the timing interval. Link grouped detail tables to source records.

## Cumulative completion

- Draw one right-continuous step line per method. Divide completed periods by all comparable periods in the panel. Keep measured, unfinished periods in the denominator. State how interrupted periods were handled.
- Keep method colors consistent across panels. Place circles on the curves at the chosen times. Label the measured percentages. If labels coincide, show the shared value once.
- State observation times and inclusive or exclusive deadlines. Use common axes for
  comparable panels. Label missing measurements as pending.
- To show when a method first falls behind, compare rates after processing all events
  at each timestamp. Mark the first strict deficit independently of the sample labels.
  Omit the marker when no deficit occurs.

## Verify and deliver

Check the labeled values against the run records. For event curves, check the boundary values and any first-lag marker against the timestamps. Inspect the exported image at its intended size. Deliver the figure in the requested format and location, with a link to the data or report used.
