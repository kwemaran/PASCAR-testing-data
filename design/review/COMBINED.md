# Combined stress screen for PASCAR

Hold the order. No physical measurements. All 29 files in the archived manifest verified on 88b777a. Running corners.py, limits.py, ringing.py and retest.py in design/review reproduced the committed CSVs. Run combined.py last with Python 3.

| Independent screen | Above threshold |
|---|---|
| Internal disconnect voltage over 83.52 V | 94 of 810 |
| SW over 100 V operating or 105 V absolute | 58 or 52 respectively of 72 with the fitted RC values |
| Estimated part temperature over 125 °C | 486 of 2592 part and cooling combinations |

The combined experiment pairs 42 V × 6.42 A (269.64 W available), 81.2 V normal internal bus, 150 kHz, 110 µH and 60 °C ambient with a subsequent loss of load at assumed upper trip 83.12848 V. Use 1664 µF, normal peak choke current 7.034 A, two edge durations, six inductances, three node capacitances, four delays, four bank resistances and three cooling pairs. The 1728 rows pair steady temperatures with a transient. They do not model temperature evolution. The tank is linear, so the 6.42 A result is scaled to 7.034 A after removing its DC offset. Assuming full choke current excites the parasitic tank and the ring coincides with the highest internal bus is intentionally pessimistic. Nonlinear capacitance, actual current commutation, clamps, layout extraction, cable energy and J4 voltage remain outside this model.

44 rows satisfy all three screens. In 144 cases with 5 or 25 µs delay, 5 or 10 mΩ bank resistance and 5/10 K/W cooling for Q1/D7, all satisfy temperature and internal voltage criteria. 128 exceed the SW operating limit and 112 exceed the absolute maximum. These are combinations of assumptions, not failure probabilities. See [TI limits](https://www.ti.com/lit/ds/symlink/lm5122.pdf), [case data](combined.csv) and [limitations](REVISION.md).
