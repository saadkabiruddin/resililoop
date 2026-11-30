# Preliminary host evaluation snapshot

Source session: `matrix-20261110-231635`, started November 10, 2026.
See `session.json` for the harness configuration.

Generated with:

```powershell
py eval/analyze.py runs/matrix-20261110-231635 --out results/local-matrix
```

One trial per cell; 28 planned cells, 27 included in the aggregate.
`runs.csv` retains the excluded physics-only flooding result and its validity
flags. A 100% rate here represents a single trial, not an estimated reliability.

These files are preserved as generated. In particular, the timing tables and
plots contain response times inflated by 2^32 microseconds, with matching
deadline counts. They come from a 32-bit release-time overflow in the host
controller (fixed after this session; see the repository README) and are
measurement artifacts, not evidence of hardware timing or schedulability. The
same wrap caused the analyzer's reset flag on the physics-only flooding run.

`ttd_vs_h.png` was added later from `roc.csv` with `eval/plot_threshold.py`;
it is the threshold figure used in the paper.

Replay detection did not prevent large temperature deviations. Legitimate
ambient disturbances triggered false alarms with physics enabled and poor
mitigation. See the repository README for the interpretation and limitations.

`roc.png` is an offline threshold sweep of the same logged session, not an
independent validation experiment. Raw telemetry is ignored by Git and is not
included in this snapshot; rerunning analysis requires the original local run
folder or a new evaluation session.
