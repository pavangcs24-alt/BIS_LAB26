print("Pavan G - 1BM24CS200")

import numpy as np
import pandas as pd

# Sample gene expression dataset
data = {
    "Gene1": [2.1, 2.5, 2.3, 8.1, 8.5, 8.3],
    "Gene2": [3.0, 3.2, 2.8, 7.5, 7.8, 7.6],
    "Gene3": [4.0, 4.2, 3.8, 4.1, 4.3, 4.0],
    "Condition": [
        "Healthy", "Healthy", "Healthy",
        "Cancer", "Cancer", "Cancer"
    ]
}

df = pd.DataFrame(data)

# Separate healthy and cancer samples
healthy = df[df["Condition"] == "Healthy"]
cancer = df[df["Condition"] == "Cancer"]

# Calculate average gene expression
healthy_avg = healthy.drop(
    columns=["Condition"]
).mean()

cancer_avg = cancer.drop(
    columns=["Condition"]
).mean()

# Identify differentially expressed genes
difference = abs(cancer_avg - healthy_avg)

selected_genes = difference[
    difference > 2.0
].index.tolist()

print("Selected Genes:", selected_genes)

# New patient sample
new_sample = {
    "Gene1": 7.9,
    "Gene2": 7.4,
    "Gene3": 4.2
}

# Calculate expression score
score = np.mean([
    new_sample[gene] for gene in selected_genes
])

# Classification
threshold = 5.0

if score > threshold:
    print("Prediction: Cancerous")
else:
    print("Prediction: Healthy")

print("Expression Score:", score)
