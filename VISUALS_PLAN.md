# Visuals Plan: Time Series Analysis study site

Plan for figures (`<<SVG:name>>`), step-through animations (`<<ANIM:name>>`) and interactive diagrams. Lessons are intuition-first and the exam asks for "show that" derivations and numericals, so a visual earns a place only if it (a) makes a hard idea click faster than prose, or (b) walks through a process the exam asks you to explain or compute step by step.

Every number below was computed with Python (numpy 2.4, scipy 1.18). The scripts are in the session scratchpad (`vscripts/tsa_numbers.py`, `vscripts/extra_numbers.py`, `vscripts/build_rw_fan.py`) and their output is saved as `visuals/numbers_output.txt`. Re-run a script before you change a number.

## Status (all "must" items and most "nice" items are built and inserted)

Generators: `tools/visuals/` (`build_rw_fan.py`, `build_ch4_5.py`, `build_ch6_11.py`, shared `svglib.py`; numbers in `tsa_numbers.py`, `extra_numbers.py`; `shoot.cjs` takes the screenshots). Re-run a script after changing a number; never hand-edit the SVGs.

| Type | File | Lesson (placed after) |
|---|---|---|
| ANIM | `ma_slide_multiply` | 02_2, after the slide-and-multiply table |
| SVG | `ar1_vs_random_walk_fan` | 04_2 random-walk section; reused compact in 06_2 after "Why Is a Unit Root Bad?" |
| ANIM | `ratio_to_ma` | 03_2, after Step 2 (centring) |
| SVG | `unit_circle_roots` | 04_3, after the AR(2) factorisation worked example (has the inverse-roots note and the sqrt 2 slide correction) |
| SVG | `ar2_stationarity_triangle` | 04_3, after the six-model table (slide "modulus 2" correction in caption) |
| SVG | `psi_weights_arma11` | 04_5, after the psi-weights of (0.7, 0.5) |
| SVG | `acf_shapes` | 05_1, end of "Reading a Correlogram" |
| SVG | `acf_pacf_signatures` | 05_2, after the identification table |
| ANIM | `seasonal_difference` | 06_4, after the quarterly example (uses the lesson's data 10, 14, 8, 12, ...) |
| SVG | `airline_acf` | 06_5, after "With the slides' numbers" (theta = -0.4, Theta = -0.6, as in the lesson) |
| SVG | `box_jenkins_loop` | 07_1, after the opening paragraph |
| ANIM | `forecast_fan` | 08_1, after the closed-form Var[e_n(l)] |
| SVG | `es_weights` | 08_3, after the weights table (alpha 0.3 vs 0.1, as in the lesson) |
| SVG | `short_vs_long_memory` | 09_1, after "The Problem" |
| SVG | `frac_diff_weights` | 09_2, after the weights table |
| SVG | `rs_range` | 09_3, after the one-block calculation |
| SVG | `periodogram_four_points` | 09_4, after the Parseval paragraph |
| SVG | `var_impulse_response` | 10_4, after the impulse-response paragraph |
| SVG | `spurious_vs_cointegration` | 11_1, after the leash analogy |
| ANIM | `ecm_gap` | 11_2, after the half-life paragraph |

Not built: Granger timeline (11_4), stationarity vertical slices (01_3), AR(2)-through-the-triangle animation. Below, items 6, 8 and 18 changed during the build: the seasonal difference and airline figures use the lessons' own numbers, not the ones first planned.

## Rules used throughout

- **SVG:** a `viewBox` about 440 units wide (this keeps 15 px text readable on a 390 px phone), `width="100%"`, `max-width` 560 to 620 px, `system-ui` font, a white background rect, light fills, and `<marker>` arrowheads. Blue `#2563eb` = series / positive, orange `#ea580c` = the second series / negative, dashed dark = theory band.
- **ANIM:** the shared `player.js`/`player.css`; the scene is a pure function of `t`, each stop shows the end of its step, captions carry the numbers, and colours come from the player's CSS variables so dark mode works.
- **Data:** simulated data uses a fixed seed (stated in the figure), and theory lines use exact formulas, not simulation.

---

## Prioritised list

Priority: **must** = build before the exam; **nice** = only if time allows. The order is by value.

### 1. MA slide and multiply. `02_2_shock_bookkeeping`, ANIM, must, BUILT
- **Shows:** X_t = Z_t + 0.7Z_{t-1} − 0.2Z_{t-2} as a row of shock boxes (−0.2, 0.7, 1 under Z_{t-2}, Z_{t-1}, Z_t). A copy for X_{t+k} slides one column per lag; the shared columns are highlighted, multiplied and summed, and the ACF bars build up in a side panel.
- **Why:** it is the core derivation move of the course (MA ACF, airline model, VMA), and the cut-off becomes something you can see: the lists stop overlapping.
- **Numbers:** γ(0)/σ² = 0.04 + 0.49 + 1 = 1.53; γ(1)/σ² = −0.14 + 0.7 = 0.56, ρ(1) = 0.366; γ(2)/σ² = −0.2, ρ(2) = −0.131; γ(3) = 0. These match the lesson's 0.37 and −0.13.
- **Steps:** 6 (lists → lag 0 → lag 1 → lag 2 → lag 3, no overlap → cut-off summary).

### 2. AR(1) levels off, random walk fans out. `04_2_ar1_random_walk` (and `06_2_unit_roots`), SVG, must, BUILT
- **Shows:** two stacked panels on the **same vertical scale**, each with 40 paths built from the same shocks (numpy `default_rng(2024)`, t = 0..100, Y_0 = 0). The top panel is AR(1) with φ = 0.7 and the bottom is the random walk. Dashed ±2 sd theory bands: AR uses the exact √((1−φ^{2t})/(1−φ²)), which settles at ±2/√0.51 = **±2.80**; RW uses ±2√t, reaching **±20 at t = 100**.
- **Why:** "constant mean but not stationary" is abstract until you see the band keep opening. The professor's slides use the same idea ("random walks fan out", "stationary AR(1) levels off").
- **Check values:** sample sd at t = 100 is 1.58 for AR (theory 1.40) and 10.52 for RW (theory 10). The share of paths outside the band at t = 100 is 0.050 for AR and 0.025 for RW. Ranges: AR −4.75..4.85, RW −23.47..24.72.

### 3. AR(2) stationarity triangle. `04_4_ar2_yule_walker`, SVG, must
- **Shows:** the (φ1, φ2) plane with the triangle corners (−2, −1), (2, −1), (0, 1) and the edges φ1 + φ2 < 1, φ2 − φ1 < 1, |φ2| < 1. The parabola φ2 = −φ1²/4 is shaded underneath as the "complex roots: pseudo-cycles" region. The six slide examples are plotted as points, each labelled with its verdict:

| (φ1, φ2) | roots of 1 − φ1z − φ2z² | moduli | type | verdict |
|---|---|---|---|---|
| (0.5, 0.3) | −2.840, 1.174 | 2.84, 1.174 | real | stationary |
| (1.2, −0.5) | 1.2 ± 0.748i | 1.414, 1.414 | complex | stationary, pseudo-period 11.27 |
| (−0.6, 0.35) | 2.752, −1.038 | 2.752, 1.038 | real | stationary (just) |
| (0.8, 0.4) | −2.871, 0.871 | 2.871, 0.871 | real | not |
| (0.3, −1.1) | 0.136 ± 0.944i | 0.953, 0.953 | complex | not |
| (−0.9, 0.3) | 3.863, −0.863 | 3.863, 0.863 | real | not |

- **Why:** the exam asks "is this AR(2) stationary?", and the picture turns three inequalities into one glance. It also explains why some AR(2) ACFs oscillate (the points under the parabola).
- **Note:** a slide says the roots of (1.2, −0.5) have "modulus 2". The modulus is √2 = 1.414 (its square is 2); the slide's own table gives 1.41. Use 1.414.
- **Nice add-on (ANIM, later):** a point moving through the triangle with the matching simulated path next to it. This is the slides' "AR(2) paths as the parameters move through the triangle".

### 4. Roots and the unit circle. `04_3_backshift_roots`, SVG, must
- **Shows:** the complex z-plane with the unit circle and these roots: AR(1) φ = 0.7 at z = 1.429; AR(2) (0.5, 0.3) at −2.84 and 1.174; AR(2) (1.2, −0.5) at 1.2 ± 0.748i (|z| = 1.414); ARIMA(1,1,1) AR part (1 − 0.2B)(1 − B) at z = 5 and **z = 1 exactly, on the circle (unit root)**; MA 1 − 0.5B at z = 2 (invertible). Points outside the circle are green ticks, on or inside are red crosses.
- **Why:** "roots outside the unit circle" is the phrase students recite without meaning. Pair the picture with one sentence: |z| > 1 ⇔ |1/z| < 1 ⇔ the weights φ^j shrink.
- **Framing note:** FPP3 and R's `gg_arma()` plot **inverse** roots, which must lie *inside* the circle. Add a small caption warning that both conventions say the same thing, so a student who looks at other sources is not confused.

### 5. Three ACF shapes side by side. `05_1_sample_acf` (reuse in `05_2_pacf_identification`), SVG, must
- **Shows:** four small correlograms (lags 1 to 20) with the same axes:
  - MA(2) cut-off: 0.366, −0.131, then 0 (from item 1).
  - AR(1) φ = 0.7, geometric: 0.70, 0.49, 0.343, 0.240, 0.168, 0.118, ...
  - AR(1) φ = −0.5, alternating: −0.5, 0.25, −0.125, 0.0625, −0.031.
  - Random walk sample ACF (n = 200, `default_rng(3)`), very slow: 0.957, 0.918, 0.879, 0.848, 0.817, ... 0.267 at lag 20. Next to it, the ACF of its first difference: all |r_k| < 0.142 = 2/√199 except r_3 = −0.112 (inside the band). Draw the ±0.142 band.
- **Why:** model identification is pattern matching, and students need the four pictures in their heads. Put them side by side, not in four separate lessons.
- **PACF companion row for 05_2:** AR(1) φ = 0.7 has a PACF of 0.7 at lag 1 and 0 after. MA(1) θ = 0.5 has a PACF of 0.4, −0.1905, 0.0941, −0.0469, 0.0234, from φ_kk = −(−θ)^k(1−θ²)/(1−θ^{2(k+1)}). This gives the "ACF cuts off ↔ PACF decays" duality as a 2x2 grid.

### 6. Forecast fan opening to ±1.96√γ0. `08_1_mmse_forecasts`, ANIM, must
- **Shows:** the model Y_t = 2 + 0.6Y_{t−1} + a_t, σ² = 1, from y_n = 8 (the slides' Example 1). Each step adds one lead time: the forecast dot moves toward μ = 5, and the 95% band widens as V(e_n(l)) gains the term ψ²_{l−1} = 0.36^{l−1}.

| l | forecast | V(e_n(l)) | 95% PI |
|---|---|---|---|
| 1 | 6.800 | 1.0000 | (4.84, 8.76) |
| 2 | 6.080 | 1.3600 | (3.79, 8.37) |
| 3 | 5.648 | 1.4896 | (3.26, 8.04) |
| 4 | 5.389 | 1.5363 | (2.96, 7.82) |
| 5 | 5.233 | 1.5531 | (2.79, 7.68) |
| 6 | 5.140 | 1.5591 | (2.69, 7.59) |
| 10 | 5.018 | 1.5624 | (2.57, 7.47) |
| ∞ | 5.000 | 1.5625 = γ0 | (2.55, 7.45) = 5 ± 1.96·1.25 |

- **Why:** "the error variance tends to the series variance" is a standard "show that" and "explain" question. The animation makes the final step visible: the band stops growing at exactly the series' own spread, drawn as a dashed line at 5 ± 2.45.
- **Framing (from FPP3):** shade the bands and say what they mean. Optionally ghost about 20 simulated futures behind the band, as FPP3 does with sample paths.

### 7. Box–Jenkins loop. `07_1_information_criteria` (the chapter opener; reuse in `07_3_diagnostics`), SVG, must
- **Shows:** a flowchart. Plot and transform (log if the variance grows) → difference until stationary (ADF/KPSS; choose d, D) → **identify** (ACF/PACF, AIC/BIC) → **estimate** (YW / LS / MLE) → **diagnose** (residual ACF, Ljung–Box Q, normality). From the diagnose step, a "residuals not white" arrow goes back to identify, and an "OK" arrow goes forward to **forecast**. Each box carries a one-line "what you compute here".
- **Why:** the exam asks you to "explain the Box–Jenkins methodology". The loop back is the point that prose under-sells. FPP3 has the same structure (Fig. 9.12) with a loop back from the residual check.
- **Arrows:** use markers, and route the loop-back arrow down the left side so it crosses no box.

### 8. Seasonal differencing cancels the pattern. `06_4_cycles_seasonality`, ANIM, must
- **Shows:** quarterly data from the ratio-to-MA example: 30, 45, 60, 35 | 34, 50, 66, 40 | 38, 56, 72, 44. Each step draws an arc from Y_t back to Y_{t−4} and drops the difference into a second panel: ∇₄Y = **4, 5, 6, 5, 4, 6, 6, 4**. The zig-zag disappears and only the year-on-year growth is left.
- **Then:** a closing step with the notation trap: ∇₄ = 1 − B⁴ (one lag-4 difference) is not ∇⁴ = (1 − B)⁴.
- **Why:** students mix up ∇_s and ∇^s and do not see why 1 − B^s kills a fixed seasonal pattern. The arcs show that "same quarter last year" is being subtracted.

### 9. Ratio-to-moving-average, centring. `03_2_ratio_to_moving_average`, ANIM, must
- **Shows:** the same 12 quarters. A 4-wide window slides along; each 4-term MA (42.5, 43.5, 44.75, 46.25, 47.5, 48.5, 50, 51.5, 52.5) is drawn **between** two quarters, then neighbouring pairs average down onto a quarter: T_3 = 43, then 44.125, 45.5, 46.875, 48, 49.25, 50.75, T_10 = 52. Next come the ratios Y/T: 1.395, 0.793, 0.747, 1.067, 1.375, 0.812, 0.749, 1.077. The quarterly averages are 0.748, 1.072, 1.385, 0.8025 (sum 4.0075), normalised to **0.747, 1.070, 1.382, 0.801**.
- **Why:** this is a direct midsem numerical, and the 2×4 centring step is the usual point of confusion. A window that visibly "sits between quarters" explains why centring is needed.

### 10. ECM: the gap decays back to equilibrium. `11_2_ecm`, ANIM, must
- **Shows:** ∇Y_t = 0.2(2X_{t−1} − Y_{t−1}) + ... with X held fixed. A shock pushes Y 10 units below 2X. Each step closes 20% of the remaining gap: 10, 8, 6.4, 5.12, 4.096, 3.277, 2.621, 2.097, 1.678, 1.342, 1.074. Mark the half-life ln 0.5 / ln 0.8 = **3.11 periods**. Show the level picture (Y returning to the line 2X) and the ECT bars shrinking.
- **Why:** "interpret α" and "half-life" are exam staples. The animation gives the ADL to ECM algebra (a_1 = 0.8, b_0 = 0.3, b_1 = 0.1 → α = 0.2, θ = 2) a physical meaning.

### 11. Spurious regression vs cointegration (the leash). `11_1_spurious_cointegration`, SVG, must
- **Left panel:** two independent random walks with a fixed seed, captioned with Monte Carlo results (2000 replications, `default_rng(11)`). The share of OLS |t| > 1.96 is **0.49 (T = 20), 0.68 (T = 50), 0.77 (T = 100), 0.89 (T = 500)**, and the median R² is about 0.17. The control with white-noise regressors rejects 0.05 of the time. The message: significance gets *worse* with more data.
- **Right panel:** a common trend I_t (random walk) with x = 0.6I + v and y = I + u. Draw both paths and, underneath, the combination y − x/0.6 = u − v/0.6, which is stationary with variance 1 + 1/0.36 = **3.78**. Murray's "drunk and her dog" (the leash) is the analogy for the caption.
- **Why:** this is the single most important intuition in chapter 11, and the two panels together say "unrelated walks drift apart; a cointegrated pair cannot".

### 12. Exponential smoothing weights. `08_3_exponential_smoothing`, SVG, nice
- Bars for the weight on y_{T−j}: α = 0.3 gives 0.300, 0.210, 0.147, 0.103, 0.072, 0.050, 0.035, 0.025 (the first 8 sum to 0.942). α = 0.7 gives 0.700, 0.210, 0.063, 0.019, 0.006, ... Also show a worked level update with s_0 = 10 and y = 10, 12, 11, 15, 14, which gives s = 10, 10.6, 10.72, 12.004, 12.603. (FPP3 shows these weights as a table with α = 0.2 to 0.8; bars make the "memory length" easier to see.)

### 13. R/S range. `09_3_hurst`, ANIM, nice
- y = (2, 4, 3, 5, 6, 4, 7, 5), ȳ = 4.5. The cumulative deviations Z = −2.5, −3, −4.5, −4, −2.5, −3, −0.5, 0 are drawn as a running path that ends at 0 (a built-in check). Mark R = 0 − (−4.5) = 4.5 as a bracket, then S = 1.5 (divisor n) and R/S = 3. Tie it to Hurst's reservoir story: R is the dam capacity needed.

### 14. Short vs long memory ACF. `09_1_persistence`, SVG, nice (close to must)
- Two curves with the same ρ1 = 2/3: AR(1) φ = 2/3 and ARFIMA d = 0.4 (exact ρ_k = Γ(k+d)Γ(1−d)/(Γ(k−d+1)Γ(d))). At k = 10 they are 0.017 vs 0.424; at k = 50, 1.6e−9 vs 0.307; at k = 100, ≈0 vs 0.267. Use linear lag axes from 1 to 100, plus an inset on log-log axes where the hyperbolic decay becomes a straight line of slope 2d − 1 = −0.2.

### 15. Fractional differencing weights. `09_2_arfima`, SVG, nice
- π_j for d = 0.4: 1, −0.4, −0.12, −0.064, −0.0416, −0.030, −0.023, −0.0184, −0.0152. Next to them, d = 1: 1, −1, 0, 0, ... The ordinary difference stops after one lag; the fractional one keeps subtracting a little forever.

### 16. Periodogram as matching against waves. `09_4_periodogram_gph`, SVG, nice
- y = (2, −1, 0, −1), T = 4: I(1/4) = 1, I(1/2) = 4, I(3/4) = 1, and the total 6 = Σy² (Parseval). Show the data lined up against the period-2 wave (1, −1, 1, −1), whose match is 4 and gives I = 16/4 = 4. Optional second panel: a GPH log-log sketch with slope −2d (the notes' example b̂ = −0.6 gives d̂ = 0.3 and Ĥ = 0.8).

### 17. VAR impulse response decays at the largest eigenvalue. `10_4_var`, SVG, nice
- Φ = [[0.5, 0.2], [0.3, 0.4]] has eigenvalues 0.7 and 0.2. The response to a unit e1 shock, (y1, y2) for j = 0..6: (1, 0), (0.5, 0.3), (0.31, 0.27), (0.209, 0.201), (0.1447, 0.1431), (0.101, 0.1007), (0.0706, 0.0706). Overlay the dashed envelope 0.7^j to show that the slowest eigenvalue sets the decay rate. The mean example μ = (I − Φ)⁻¹(1, 2)' = (4.167, 5.417)' fits in the caption.

### 18. Airline model ACF spikes. `06_5_arima_sarima`, SVG, nice
- A correlogram for lags 1 to 15 with spikes only at 1, 11, 12 and 13. Use the notes' practice values θ = −0.3, Θ = −0.5: ρ1 = −0.275, ρ12 = −0.4, ρ11 = ρ13 = +0.110. Annotate "ρ11 = ρ13 = ρ1·ρ12". The shock list (1, θ, Θ, θΘ) at lags 0, 1, 12, 13 reuses the box style of item 1. A seasonal AR(1)_12 contrast (Φ = 0.8: 0.8, 0.64, 0.512 at lags 12, 24, 36) can sit underneath.

### 19. Granger causality in time. `11_4_granger_causality`, SVG, nice
- The slides' system: X_t = 0.5X_{t−1} + u_t, Y_t = 0.5Y_{t−1} + 0.4X_{t−1} + e_t. Use a fixed-seed simulation of 60 points and highlight a few X spikes followed by Y bumps one step later. Annotate with arrows (markers) from X_{t−1} to Y_t, with no arrow from Y to X. Compute the simulation before drawing.

### 20. Stationarity as a vertical slice. `01_3_stationarity`, SVG, nice
- Reuse the paths from item 2. Draw vertical slices at t = 25, 50 and 100 with small histograms: the AR slices look the same, and the RW slices widen. This is the slides' "first-order stationarity in pictures". It can be a variant generated by the same script, `build_rw_fan.py`.

### 21. ψ-weights of ARMA(1,1). `04_5_arma_weights`, SVG, nice
- The slides' model Y_t = 0.7Y_{t−1} + a_t − 0.4a_{t−1} has ψ = 1, 0.3, 0.21, 0.147, 0.103, 0.072, 0.050. Draw the bars next to the pure AR(1) 0.7 weights (1, 0.7, 0.49, ...): the MA part cuts only the first step, and the AR part sets the decay after that.

---

## Lessons that need no visual

`01_1_why_time_series`, `01_2_four_functions`, `02_1_white_noise`, `02_3_multiply_and_expect`, `02_4_unrolling` (item 21's bars could double here), `02_5_mean_variance_tricks`, `05_2` (uses item 5's PACF row), `06_1_differencing_trends` (a table of numbers works better than a picture), `06_3_unit_root_tests` (the ADF null distribution would need a 1000-sample simulation for a modest gain; skip unless there is time), `07_2_estimation`, `08_2_accuracy_measures`, `08_4_holt_winters` (Holt's level and slope updates are clearer as a table), `10_1` to `10_3` (matrix algebra; a picture adds little), `11_3_cointegration_tests`, and all practice, mock and formula pages.

## Excalidraw: not recommended

None of these topics needs a pannable, zoomable canvas. The only candidate is a course-wide "which derivation move answers which question" map, and a static SVG or a Markdown table does that job without adding about 2 MB to the bundle. Revisit only if the user asks for a concept map.

## Online sources consulted (structure only; nothing copied)

- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (3rd ed.):
  - [Prediction intervals](https://otexts.com/fpp3/prediction-intervals.html): shaded 80% and 95% bands that widen with the horizon, plus simulated sample paths.
  - [Simple exponential smoothing](https://otexts.com/fpp3/ses.html): a weight table for α = 0.2 to 0.8.
  - [Stationarity and differencing](https://otexts.com/fpp3/stationarity.html): a "which of these are stationary?" grid, raw vs differenced ACF side by side, stacked panels for the transform chain.
  - [ARIMA modelling in fable](https://otexts.com/fpp3/arima-r.html): the modelling flowchart with a loop back from the residual check, and inverse roots plotted inside the unit circle.
- AR(2) triangle and complex-root parabola framing: [vbstat notes, Stationarity of AR(2)](https://vbstat.github.io/note/time-series-analysis/Stationarity_Ar(2)_ACF.pdf), [SFU ECON 818, Stationarity of AR(2)](https://www.sfu.ca/~baa7/Teaching/econ818/StationarityAR2.pdf), [Berkeley STAT 153 lecture code (np.roots check)](https://stat153.berkeley.edu/fall-2025/codelecturetwenty153248fall2025).
- Cointegration as "a drunk and her dog" (Murray, 1994): [R-bloggers, Introduction to Cointegration and Pairs Trading](https://www.r-bloggers.com/2011/04/introduction-to-cointegration-and-pairs-trading/), [ULisboa lecture notes](https://repositorio.ulisboa.pt/bitstreams/c549bf3d-9ed0-4fd5-abb4-5a06f4c9877e/download).
- Explorable-explanation style (prose beside a manipulable picture, one idea per graphic): [Explorable explanation (Wikipedia)](https://wikipedia.com/wiki/Explorable_explanation), [awesome-explorables list](https://github.com/blob42/awesome-explorables) (setosa.io's Explained Visually is listed there).
- [Lancaster MATH334 notes](https://www.lancaster.ac.uk/~prendivs/accessible/math334/MATH334Notes2019.tex/S3.html): the ±2/√n white-noise band on sample ACFs.
- The professor's slides (`L01` to `L08`): the "Animation:" ideas mined for items 2, 3, 6, 10, 11, 13, 19 and 20.
