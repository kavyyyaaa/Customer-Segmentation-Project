# Customer Segmentation for Marketing

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# -----------------------------
# Step 1: Load Dataset
# -----------------------------
df = pd.read_csv("dataset/Ecommerce Customers.csv")
print("Dataset Loaded Successfully ")
print(df.head())

# -----------------------------
# Step 2: Select Relevant Features
# -----------------------------
X = df[['Avg. Session Length', 'Time on App', 'Time on Website', 'Length of Membership']]

# -----------------------------
# Step 3: Feature Scaling
# -----------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -----------------------------
# Step 4: Find Optimal Clusters (Elbow Method)
# -----------------------------
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.plot(range(1, 11), wcss, marker='o')
plt.title('Elbow Method for Optimal K')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')
plt.show()

# -----------------------------
# Step 5: Apply KMeans Clustering
# -----------------------------
kmeans = KMeans(n_clusters=4, init='k-means++', random_state=42)
df['Cluster'] = kmeans.fit_predict(X_scaled)

# -----------------------------
# Step 6: Analyze Cluster Characteristics
# -----------------------------
cluster_summary = df.groupby('Cluster')[['Avg. Session Length', 'Time on App', 'Time on Website', 'Length of Membership', 'Yearly Amount Spent']].mean()
print("\nCluster Summary:\n", cluster_summary)

# -----------------------------
# Step 7: Visualize Clusters
# -----------------------------
sns.scatterplot(x='Time on App', y='Yearly Amount Spent', hue='Cluster', data=df, palette='viridis')
plt.title('Customer Segments based on App Usage and Spending')
plt.show()

# -----------------------------
# Step 8: Export for Tableau
# -----------------------------
df.to_csv('customer_segments.csv', index=False)
print("\nSegmented dataset exported to 'customer_segments.csv' ")
