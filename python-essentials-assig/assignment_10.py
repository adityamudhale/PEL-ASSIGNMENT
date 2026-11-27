import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,20,30,40,50]

# Line Graph
plt.figure()
plt.plot(x,y)
plt.title("Line Graph")

# Bar Chart
plt.figure()
plt.bar(x,y)
plt.title("Bar Chart")

# Scatter Plot
plt.figure()
plt.scatter(x,y)
plt.title("Scatter Plot")

# Box Plot
plt.figure()
plt.boxplot(y)
plt.title("Box Plot")

# Pie Chart
plt.figure()
plt.pie(y, autopct="%1.1f%%")
plt.title("Pie Chart")

plt.show()
