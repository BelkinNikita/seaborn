import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ---------------- DATA ----------------
data = pd.DataFrame({
    "x": np.random.randn(100),
    "y": np.random.randn(100),
    "category": np.random.choice(["A", "B", "C"], 100)
})

tips = sns.load_dataset("tips")

# ---------------- STATE ----------------
current_plot = 0

plot_names = [
    "Scatter",
    "Line",
    "Histogram",
    "Boxplot",
    "Regression",
    "KDE",
    "Heatmap",
    "Pairplot"

]

# ---------------- DRAW FUNCTION ----------------
def draw():
    plt.clf()

    plt.title(plot_names[current_plot])

    if current_plot == 0:
        sns.scatterplot(data=data, x="x", y="y", hue="category")

    elif current_plot == 1:
        sns.lineplot(data=data, x="x", y="y")

    elif current_plot == 2:
        sns.histplot(data=data, x="x", bins=20, kde=True)

    elif current_plot == 3:
        sns.boxplot(data=tips, x="day", y="total_bill")

    elif current_plot == 4:
        sns.regplot(data=data, x="x", y="y")

    elif current_plot == 5:
        sns.kdeplot(data=data, x="x", fill=True)

    elif current_plot == 6:
        corr = data.corr(numeric_only=True)
        sns.heatmap(corr, annot=True, cmap="coolwarm")

    elif current_plot == 7:
        plt.clf()
        sns.pairplot(tips, hue="sex")
        plt.show()
        return


    plt.draw()

# ---------------- KEY HANDLER ----------------
def on_key(event): # controlled by Left and Right buttons
    global current_plot

    if event.key == "right":
        current_plot = (current_plot + 1) % len(plot_names)

    elif event.key == "left":
        current_plot = (current_plot - 1) % len(plot_names)

    draw()

# ---------------- SETUP ----------------
sns.set_style("whitegrid")

fig = plt.figure()
fig.canvas.mpl_connect("key_press_event", on_key)

draw()
plt.show()