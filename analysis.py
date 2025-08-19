# Contact (required): 24ds2000110@ds.study.iitm.ac.in
# Interactive Marimo notebook: sliders, dependencies, dynamic markdown.
# Notes on data flow are in the cell comments.

import marimo
app = marimo.App()  # IMPORTANT: literal marimo.App so the parser detects it

# --- Cell 0: Provide `marimo` to the graph ONCE --------------------------------
@app.cell
def _():
    import marimo as _m
    marimo = _m           # create a single graph variable named `marimo`
    return marimo

# --- Cell 1: Title/help (uses `marimo`) ---------------------------------------
@app.cell
def _(marimo):
    marimo.md(
        "# Interactive Relationship Demo (Marimo)\n\n"
        "Use the sliders to change sample size and noise; all downstream cells "
        "recompute automatically (reactive execution)."
    )
    return

# --- Cell 2: Imports & RNG (exports np, pd, rng) ------------------------------
@app.cell
def _():
    import numpy as np
    import pandas as pd
    rng = np.random.default_rng(42)  # reproducible
    return np, pd, rng

# --- Cell 3: UI controls (exports n, noise; uses `marimo`) --------------------
@app.cell
def _(marimo):
    n = marimo.ui.slider(start=50, stop=1000, step=50, value=200, label="Sample size n")
    noise = marimo.ui.slider(start=0.0, stop=2.0, step=0.1, value=0.5, label="Noise scale σ")
    marimo.hstack([n, noise])
    return n, noise

# --- Cell 4: Generate base data (depends on n) --------------------------------
# Inputs: np, pd, rng, n  -> Outputs: df (x, eps)
@app.cell
def _(np, pd, rng, n):
    x = rng.normal(0, 1, n.value)
    eps = rng.normal(0, 1, n.value)
    df = pd.DataFrame({"x": x, "eps": eps})
    return df

# --- Cell 5: Construct response & correlation (depends on df, noise) ----------
# Inputs: df, noise  -> Outputs: df2 (adds y), corr
@app.cell
def _(df, noise):
    y = 2 * df["x"] + noise.value * df["eps"]
    df2 = df.copy()
    df2["y"] = y
    corr = df2["x"].corr(df2["y"])
    return corr, df2

# --- Cell 6: Dynamic markdown (uses `marimo`; depends on corr, n, noise) ------
@app.cell
def _(marimo, corr, n, noise):
    marimo.md(
        "### Relationship summary\n\n"
        f"- Sample size **n = {n.value}**\n"
        f"- Noise scale **σ = {noise.value:.1f}**\n"
        f"- Correlation **r(x, y) = {corr:.3f}**\n\n"
        "As σ increases, the relationship weakens (|r| decreases)."
    )
    return

# --- Cell 7: Peek at data (uses `marimo`; depends on df2) ---------------------
@app.cell
def _(marimo, df2):
    marimo.md("#### Sample of data (head)")
    df2.head(5)
    return

if __name__ == "__main__":
    app.run()