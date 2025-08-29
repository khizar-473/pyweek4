import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("students.csv")

# Plot bar chart
df.plot(x="Name", kind="bar", stacked=False)

# Chart labels
plt.title("Marks per Student")
plt.xlabel("Students")
plt.ylabel("Marks")

# Show chart
plt.show()
