# 🚀 Machine Learning & AI Journey

> Documenting my journey of learning, experimenting, and building projects in Machine Learning, Data Science, AI, and real-world ML systems.

---

## 📌 About This Repository

This repository contains my hands-on work in:

- Supervised and Unsupervised Machine Learning
- Data analysis, cleaning, and visualization
- Mathematics and statistics
- Web scraping and data collection
- ML algorithms implemented from scratch
- Real-world ML projects

I update this repository as I learn new concepts, implement algorithms, and build projects.

---

## 🛠️ Tech Stack & Tools

### Languages

- Python
- SQL

### Libraries

| Library | Symbol | Use |
|---|:---:|---|
| **NumPy** | 🔢 | Numerical computing, arrays, matrix math, and vectorized operations |
| **Pandas** | 🐼 | Loading, cleaning, transforming, and analyzing datasets |
| **Matplotlib** | 📊 | Creating plots and charts for data exploration and visualization |
| **Seaborn** | 🎨 | Statistical charts, heatmaps, pair plots, and distributions |
| **Scikit-learn** | 🤖 | Data preprocessing, ML models, evaluation, and pipelines |
| **BeautifulSoup** | 🥣 | Parsing HTML and extracting information from web pages |
| **Requests** | 🌐 | Fetching web pages and API data |

### Tools

Jupyter Notebook · VS Code · Git · GitHub

---

## 🤖 Supervised ML Algorithms

### Regression

| Algorithm | What it does |
|---|---|
| **Linear Regression** | Predicts continuous values by fitting a relationship between input features and the target. |
| **Ridge Regression** | Uses L2 regularization to reduce overfitting by penalizing large model weights. |
| **Lasso Regression** | Uses L1 regularization and can shrink less useful feature coefficients to zero. |
| **ElasticNet** | Combines L1 and L2 regularization. |
| **Decision Tree Regressor** | Predicts continuous values using feature-based decision rules. |
| **Random Forest Regressor** | Averages predictions from multiple decision trees. |
| **Gradient Boosting Regressor** | Builds trees in sequence, with each tree correcting previous errors. |
| **AdaBoost Regressor** | Focuses later learners on samples that were harder to predict. |
| **Support Vector Regressor (SVR)** | Predicts continuous values using Support Vector methods and a margin of tolerance. |
| **XGBoost Regressor** | Uses optimized, regularized gradient boosting for regression. |
| **Voting Regressor** | Combines predictions from multiple regression models by averaging them. |
| **Stacking Regressor** | Trains a meta-model to combine predictions from base models. |

### Classification

| Algorithm | What it does |
|---|---|
| **Logistic Regression** | Estimates class probabilities, commonly for binary classification. |
| **K-Nearest Neighbors (KNN)** | Predicts a class using the majority class among nearby data points. |
| **Naive Bayes** | Classifies data using probabilities based on Bayes’ theorem. |
| **Decision Tree Classifier** | Assigns class labels using feature-based decision rules. |
| **Random Forest Classifier** | Combines predictions from multiple decision trees. |
| **Gradient Boosting Classifier** | Builds trees sequentially to improve classification predictions. |
| **AdaBoost Classifier** | Gives more weight to samples misclassified in earlier rounds. |
| **Support Vector Classifier (SVC)** | Separates classes using a decision boundary with a wide margin. |
| **XGBoost Classifier** | Uses optimized, regularized gradient boosting for classification. |
| **Voting Classifier** | Combines predictions from multiple classifiers using voting. |
| **Stacking Classifier** | Trains a meta-classifier to combine predictions from base models. |

---

## 🔍 Unsupervised ML Algorithms

### Clustering

| Algorithm | What it does |
|---|---|
| **K-Means Clustering** | Groups data into a selected number of clusters based on distance from cluster centers. |
| **DBSCAN Clustering** | Finds dense groups of points and labels low-density points as noise. |
| **Hierarchical Clustering** | Builds a hierarchy of nested clusters by merging or splitting groups. |

### Anomaly Detection

| Algorithm | What it does |
|---|---|
| **Isolation Forest** | Detects outliers by isolating unusual observations through random feature splits. |
| **Local Outlier Factor (LOF)** | Finds anomalies by comparing a point’s local density with the density of its neighbors. |
| **DBSCAN Anomaly Detection** | Uses DBSCAN noise points to identify potential anomalies. |

### Dimensionality Reduction

| Algorithm | What it does |
|---|---|
| **PCA (Principal Component Analysis)** | Reduces the number of features while preserving directions with the most data variance. |

---

## 🏗️ Scratch Implementations

Implemented core algorithms from scratch using NumPy to understand the math behind them:

- **Linear Regression** — Implemented gradient descent to minimize Mean Squared Error (MSE) and learn model weights.
- **Logistic Regression** — Implemented sigmoid activation, binary cross-entropy loss, and gradient descent.
- **KNN** — Implemented Euclidean distance calculation and majority voting.

---

## 🗄️ Projects

### Supervised ML Assignments

#### 🏠 HomeVista House Price Prediction

Predicted residential property sale prices using **Linear Regression**. Practiced preprocessing, feature encoding, and regression evaluation using features such as `LotArea`, `YearBuilt`, and `OverallCond`. The target was `SalePrice`.

#### 👔 TalentCore Employee Turnover Prediction

Predicted whether an employee might leave using **Logistic Regression**. Compared the baseline model with L1 and L2 regularization on 900 employee records. The target was `Employee_Turnover`.

#### 🌸 Iris Flower Species Classification

Compared **KNN**, **Logistic Regression**, and **Naive Bayes** to classify Iris flower species. Used a 50% training split to simulate working with limited training data. The target was `Species`.

#### 🛒 ShopSmart Purchase Intent Prediction

Used a pruned **Decision Tree** to predict whether a website visitor would make a purchase, using 12,330 user sessions. Addressed class imbalance and evaluated the model with F1 Score. The target was `Revenue`.

### 💳 CreditWise Loan System

Built a loan approval prediction system to predict whether a loan should be approved or rejected. The project includes EDA, missing-value imputation, feature encoding, and feature engineering such as `DTI_Ratio²` and `Credit_Score²`. Compared **Logistic Regression**, **KNN**, and **Naive Bayes**; Naive Bayes achieved the best precision. The target was `Loan_Approved`.

### 🛒 E-Commerce Data Pipeline

Scraped product data from a sandbox e-commerce site, stored it in MySQL, then cleaned and visualized it using Pandas. Practiced web scraping, database ingestion, feature engineering, and price distribution analysis.

### 🛍️ SmartCart Customer Clustering System

Created customer segments for personalized marketing using 2,240 customer records and 22 features. Applied feature engineering and PCA, then compared **K-Means** and **Agglomerative Clustering**. Used the Elbow Method and Silhouette Score to assess the clusters. Agglomerative Clustering with Ward linkage and K=4 produced the best-defined segments.

---

## 🌐 Web Scraping & Data Collection

- Fetched web pages using the **Requests** library.
- Parsed HTML and extracted structured data using **BeautifulSoup**.
- Cleaned and organized scraped data into CSV files.
- Built multi-step scraping workflows across activity notebooks.

---

## 👨‍💻 Author

**Piyush Thakur**
