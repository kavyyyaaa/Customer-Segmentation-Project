📌 Project Overview
Customer segmentation helps businesses understand different types of customers based on their behavior.
In this project, we used a dataset containing customer shopping behavior and performed K-Means clustering to group customers into meaningful segments.

This helps companies:
Improve marketing strategy
Personalize offers
Identify high-value customers
Increase sales & engagement

🎯 Business Objective
To analyze customer behavior and segment them into different clusters using ML, and build an interactive Tableau dashboard for insights.

🧠 Tech Stack Used
Python
Pandas, NumPy
Matplotlib, Seaborn
Scikit-Learn
VS Code
Tableau

📊 Dataset Description
We used the following features:

Feature	Meaning
Avg. Session Length	Average time spent per session
Time on App	Minutes spent on mobile app
Time on Website	Minutes spent on website
Length of Membership	Number of years as a customer
Yearly Amount Spent	Total spending in a year

🔧 Project Workflow
1️⃣ Data Loading & Cleaning
Loaded CSV file using Pandas
Checked missing values
Performed data exploration
Identified correlations

Example code:
data = pd.read_csv("Customer_Spend.csv")
data.info()
data.describe()

2️⃣ Exploratory Data Analysis (EDA)
We plotted:
Scatter plots
Correlation heatmap
Spending trends

Key insights:
Length of Membership has strongest correlation (0.80) with spending
App usage also shows positive correlation
Website usage has almost no impact on spending

3️⃣ K-Means Clustering
Before clustering, we scaled our features using StandardScaler.
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

scaler = StandardScaler()
scaled_data = scaler.fit_transform(data)

kmeans = KMeans(n_clusters=3)
kmeans.fit(scaled_data)
We chose 3 clusters based on:
Elbow method
Cluster separation
Business logic

4️⃣ Cluster Interpretation
Cluster	Behavior Type	Characteristics
Cluster 0	High Spenders	High membership length, high app usage
Cluster 1	Average Users	Medium engagement, medium spending
Cluster 2	Low Spenders	Low app usage, low membership time
📈 Tableau Dashboard
Your dashboard contains:

1. Scatter Plot
Shows relationship between Length of Membership & Spending.
Example: Customers with 4+ years spend the most.

2. KPI Cards
Total customers
Average yearly spend
Highest spending cluster

3. Bar Chart
Cluster-wise average spending.

Example explanation:
“Cluster 0 spends the most, around ₹X on average.”
4. Pie Chart
Percentage of customers in each cluster.

Example:
“44% users fall into Cluster 1 (Average Customers).”
5. Impact of Membership Duration
Shows how spending increases with more membership years.

🔗 Integration with Tableau
After running your ML model in VS Code
You exported your final dataset (segmented_customers.csv)
Then imported the CSV into Tableau
Built visualizations & dashboard

📝 Folder Structure
Add these folders to make your repo clean:

Customer-Segmentation-Project/
│── data/
│   └── Customer_Spend.csv
│── src/
│   └── segmentation.py
│── notebooks/
│   └── EDA_and_Clustering.ipynb
│── dashboard/
│   └── Tableau_Screenshots/
│── README.md

📦 How to Run the Project
Clone repo
Install requirements
Run Python script or Jupyter notebook
Open Tableau → Connect CSV → Load dashboard

🎉 Conclusion
This project successfully segments customers and gives deep insights for marketing teams.
It is highly valuable for Data Analyst & ML roles.