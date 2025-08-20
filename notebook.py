# email: 23f1000028@ds.study.iitm.ac.in
import marimo as mo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---
# Cell 1: Load dataset
# This creates a simple dataset with two correlated variables.
x = np.linspace(0, 10, 100)
y = 2 * x + np.random.normal(0, 2, 100)
data = pd.DataFrame({"x": x, "y": y})
# ---

# ---
# Cell 2: Interactive widget
# A slider to control the smoothing window size for moving average
slider = mo.ui.slider(1, 20, value=5)
slider
# ---

# ---
# Cell 3: Apply transformation
# Data depends on 'data' (from Cell 1) and 'slider' (from Cell 2).
# Shows how cell dependencies propagate.
window = slider.value
data["y_smooth"] = data["y"].rolling(window=window).mean()
data.head()
# ---

# ---
# Cell 4: Plot output
# Depends on smoothed data, updates automatically when slider changes.
fig, ax = plt.subplots()
ax.scatter(data["x"], data["y"], alpha=0.3, label="Original")
ax.plot(data["x"], data["y_smooth"], color="red", label=f"Smoothed (window={window})")
ax.legend()
fig
# ---

# ---
# Cell 5: Dynamic Markdown
# Markdown dynamically updates based on slider value
mo.md(f"### Current smoothing window: **{slider.value}** 🔧")
# ---
