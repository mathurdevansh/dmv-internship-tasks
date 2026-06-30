# P3: Iris Flower Classification (Simple Version)
# Uses pandas, numpy, matplotlib + a bit of scikit-learn for the actual model

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# ---------------------------------------
# STEP 1: Load the Dataset
# ---------------------------------------
iris = load_iris()

# Put the data into a pandas DataFrame (easy to view and work with)
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target
df['species_name'] = df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})

print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset shape:", df.shape)

print("\nHow many flowers of each species:")
print(df['species_name'].value_counts())

print("\nBasic statistics (using pandas describe):")
print(df[iris.feature_names].describe())

# ---------------------------------------
# STEP 2: Simple Exploration with numpy + matplotlib
# ---------------------------------------

# Average measurements per species (using pandas groupby + numpy mean)
print("\nAverage measurements per species:")
print(df.groupby('species_name')[iris.feature_names].mean())

# Simple scatter plot: petal length vs petal width, colored by species
plt.figure(figsize=(7, 5))
colors = {'setosa': 'red', 'versicolor': 'green', 'virginica': 'blue'}
for species, color in colors.items():
    subset = df[df['species_name'] == species]
    plt.scatter(subset['petal length (cm)'], subset['petal width (cm)'],
                label=species, color=color)

plt.xlabel('Petal Length (cm)')
plt.ylabel('Petal Width (cm)')
plt.title('Petal Length vs Petal Width by Species')
plt.legend()
plt.savefig('petal_scatter.png')
plt.close()

print("\nScatter plot saved: petal_scatter.png")

# ---------------------------------------
# STEP 3: Prepare Data for the Model
# ---------------------------------------
X = df[iris.feature_names].values   # numpy array of features
y = df['species'].values            # numpy array of labels

# Split into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\nTraining samples: {len(X_train)}")
print(f"Testing samples: {len(X_test)}")

# ---------------------------------------
# STEP 4: Train a Simple Model (KNN)
# ---------------------------------------
# KNN is easy to understand: it looks at the 'k' closest flowers
# in the training data and picks the most common species among them.
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# ---------------------------------------
# STEP 5: Test the Model
# ---------------------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy:.2%}")

print("\nConfusion Matrix (rows = actual, columns = predicted):")
print(confusion_matrix(y_test, y_pred))

# Show predictions vs actual for the first few test samples using pandas
results_df = pd.DataFrame({
    'Actual': [iris.target_names[i] for i in y_test[:10]],
    'Predicted': [iris.target_names[i] for i in y_pred[:10]]
})
print("\nFirst 10 predictions vs actual:")
print(results_df)

# ---------------------------------------
# STEP 6: Predict a New Flower
# ---------------------------------------
sample_flower = np.array([[5.1, 3.5, 1.4, 0.2]])  # sepal_length, sepal_width, petal_length, petal_width
prediction = model.predict(sample_flower)
predicted_species = iris.target_names[prediction[0]]

print(f"\nNew flower measurements: {sample_flower[0]}")
print(f"Predicted species: {predicted_species}")

print("\nProject complete! Check petal_scatter.png for the visualization.")
