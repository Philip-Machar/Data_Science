import matplotlib.pyplot as plt
import numpy as np

# Data

months = ["07/2019", "08/2019", "09/2019", "10/2019", "11/2019"]
searches = [50, 53, 59, 56, 62]
direct = [39, 47, 42, 51, 51]
social_media = [70, 80, 90, 87, 92]

x = np.arange(len(months))  # positions for groups
width = 0.25  # width of each bar

# Plot bars

plt.bar(x - width, searches, width, label="Searches", color="#1f77b4")
plt.bar(x, direct, width, label="Direct", color="#e377c2")
plt.bar(x + width, social_media, width, label="Social Media", color="#ffbf00")

# Labels and title

plt.xlabel("months")
plt.ylabel("visitors\nin thousands", rotation=0, labelpad=40)
plt.title("Visitors by web traffic sources")
plt.xticks(x, months)

# Add numbers on top of bars

for i in range(len(months)):
    plt.text(x[i] - width, searches[i] + 1, str(searches[i]), ha="center")
    plt.text(x[i], direct[i] + 1, str(direct[i]), ha="center")
    plt.text(x[i] + width, social_media[i] + 1, str(social_media[i]), ha="center")

# Add legend

plt.legend()

# Show gridlines for readability

plt.grid(axis="y", linestyle="--", alpha=0.7)

# Show the chart

plt.show()
