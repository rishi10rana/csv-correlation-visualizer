# CSV Correlation Visualizer 

This is a beginner-friendly Python project to learn how to:
- Handle CSV files using **pandas**
- Perform a **correlation test**
- Visualize the relationship between fields using **matplotlib**

---

##  Dataset
The dataset is a simple CSV (`sample_data.csv`) containing:
- **Age** (years)  
- **Height_cm** (centimeters)  
- **Weight_kg** (kilograms)  
- **Study_Hours** (hours per day)

### Example Data (first few rows)

| Age | Height_cm | Weight_kg | Study_Hours |
|-----|-----------|-----------|-------------|
| 18  | 160       | 55        | 5           |
| 22  | 165       | 60        | 6           |
| 25  | 170       | 65        | 7           |
| 30  | 172       | 70        | 4           |
| 35  | 175       | 72        | 3           |
| 40  | 178       | 75        | 2           |
| 45  | 180       | 78        | 1           |
| 50  | 182       | 80        | 0           |

---

## How It Works
1. Reads the CSV file with `pandas`
2. Prints the dataset
3. Calculates the **correlation matrix** with `df.corr()`
4. Plots a **scatter plot** to visualize correlation

---

## Running the Project

Make sure you have pandas and matplotlib installed:

```bash
pip install pandas matplotlib
```

## Output Section

### Correlation Data

<p align="center">
  <img src="correlation_data.png" alt="First Image" width="80%"/>
</p>

### Scatter Plot
<p align="center">
  <img src="plyplot_scatter_plot.png" alt="First Image" width="80%"/>
</p>