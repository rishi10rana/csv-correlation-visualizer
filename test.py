import pandas as pd
import matplotlib.pyplot as plt

# read csv file
csv_data = pd.read_csv("./csv_handling/sample_data.csv")
print(csv_data)

## find correlation
data_corr = csv_data.corr()
print(data_corr)


## can generate data frame from this corr to store it as table in csv
data_frame1 = pd.DataFrame(data_corr)
data_frame1.to_csv("./csv_handling/new_data.csv")

# plot data using matplotlib
x = csv_data['Height_cm']
y = csv_data['Weight_kg']

plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")
plt.title("Height vs Weight Correlation")

plt.scatter(x, y,)
plt.show()