import matplotlib.pyplot as plt

# 折線圖
x = list(range(1, 11))
y = [v*v for v in x]
plt.figure()
plt.plot(x, y)
plt.title("y = x^2")
plt.xlabel("x")
plt.ylabel("y")
plt.savefig("line_plot.png")
print("Saved line_plot.png")

# 長條圖
labels = ["Alice","Bob","Cathy"]
values = [270, 250, 255]
plt.figure()
plt.bar(labels, values)
plt.title("Total Scores")
plt.xlabel("Student")
plt.ylabel("Total")
plt.savefig("bar_chart.png")
print("Saved bar_chart.png")