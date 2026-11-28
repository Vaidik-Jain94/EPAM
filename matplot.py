import matplotlib.pyplot as plt
import numpy as np


# x = np.array([2023,2024,2025,2026])
# y = np.array([15,20,35,27])
# plt.plot(x, y, marker=".",
#                markersize=30,
#                markerfacecolor="green",
#                markeredgecolor="green",
#                linestyle="dashdot",
#                linewidth=4,
#                color="blue")
# plt.show()


# x = np.array([2023,2024,2025,2026])
# y1 = np.array([15,20,35,27])
# y2 = np.array([22,28,42,56])
# y3 = np.array([33,49,78,92])

# plt.title("Class Size", fontsize=25,
#                         family="Arial",
#                         fontweight="bold",
#                         color="brown")

# line_style = dict(marker=".",
#                   markersize=30,
#                   markerfacecolor="green",
#                   markeredgecolor="green",
#                   linestyle="dashdot",
#                   linewidth=4,
#                   color="blue")

# plt.xlabel("Year", fontsize=15,
#                    family="Arial",
#                    fontweight="bold",
#                    color="brown")

# plt.ylabel("Students", fontsize=15,
#                        family="Arial",
#                        fontweight="bold",
#                        color="brown")

# plt.tick_params(axis="both",
#                 colors="brown")

# plt.plot(x, y1, **line_style)  # ** to unpack
# plt.plot(x, y2, **line_style)
# plt.plot(x, y3, **line_style)
# plt.xticks(x)
# plt.show()


# x = np.array([1,2,3,4,5])
# y = np.array([10,6,7,8,9])
# plt.grid(axis="y",
#          linewidth=2,
#          color="lightgray",
#          linestyle="dashed")
# plt.plot(x,y)
# plt.show()


# categories = np.array(["grains","sweets","protein","fruits"])
# value = np.array([10,6,7,8])
# plt.bar(categories, value, color="skyblue")
# plt.title("consumption")
# plt.xlabel("food")
# plt.ylabel("quantity")
# plt.show()


# categories = ["grains","sweets","protein","fruits"]
# value = np.array([432,235,378,567])
# colors = ["red","green","blue","yellow"]
# plt.pie(value, labels=categories,
#                autopct="%1.1f%%",
#                colors=colors,
#                explode=[0,0,0,0.1],
#                shadow=True)
# plt.title("consumption")
# plt.show()


# x1 = np.array([0,1,1,2,3,3,4,5])
# y1 = np.array([55,60,62,25,38,68,79,44])

# x2 = np.array([4,6,7,4,8])
# y2 = np.array([57,66,34,56,90])

# plt.scatter(x1,y1,color="green",
#                   alpha=0.5,
#                   s=100,
#                   label="class 1")
# plt.scatter(x2,y2,color="blue",
#                   alpha=0.8,
#                   s=100,
#                   label="class 2")

# plt.title("test scores")
# plt.xlabel("hours")
# plt.ylabel("grade")
# plt.legend()
# plt.show()


# scores = np.random.normal(loc=80,scale=10,size=100)
# scores = np.clip(scores,0,100)

# plt.hist(scores, bins=10,
#                  color="green",
#                  edgecolor="black")

# plt.title("test scores")
# plt.xlabel("hours")
# plt.ylabel("grade")
# plt.show()


x = np.array([1,2,3,4,5])
figure, axes = plt.subplots(2,2)

axes[0,0].plot(x, x*2, color="red")
axes[0,0].set_title("x*2")

axes[0,1].plot(x, x**2, color="blue")
axes[0,1].set_title("x**2")

axes[1,0].plot(x, x**3, color="green")
axes[1,0].set_title("x**3")

axes[1,1].plot(x, x**4, color="yellow")
axes[1,1].set_title("x**4")

plt.tight_layout()
plt.show()