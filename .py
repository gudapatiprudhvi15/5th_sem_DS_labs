import kagglehub

# Download latest version
path = kagglehub.dataset_download("devansodariya/student-performance-data")

print("Path to dataset files:", path)


import pandas as pd

df = pd.read_csv("your_dataset.csv")