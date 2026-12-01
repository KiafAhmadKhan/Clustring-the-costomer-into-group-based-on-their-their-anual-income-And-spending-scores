<div align="center">
  <h1>🛍️ Mall Customer Segmentation (K-Means Clustering)</h1>
  <p>An unsupervised Machine Learning clustering model built with <b>Scikit-Learn</b> and <b>Matplotlib</b> to group mall customers into distinct segments based on their <b>Annual Income</b> and <b>Spending Score</b>.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Algorithm-KMeans_Clustering-8B5CF6?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

A mall wants to understand its customer base better to improve its marketing strategy. The goal is to cluster customers into distinct groups based on:
- **Annual Income**
- **Spending Score**

This enables the marketing team to tailor targeted campaigns to each cluster's preferences and purchasing behavior.

---

## ⚙️ How It Works

1. **Synthetic Data Generation:** Generates a dataset of 100 customers with random annual incomes (`30,000`–`100,000`) and spending scores (`1`–`100`) using `np.random.seed(42)`.
2. **K-Means Clustering:** Applies `KMeans(n_clusters=3, random_state=42)` to segment customers into 3 distinct clusters.
3. **Visualization:** Plots a color-coded scatter plot (`Annual Income` vs. `Spending Score`) using `matplotlib` to visually inspect the customer segments.
4. **Interactive Prediction:** Accepts a new customer's annual income and spending score via terminal input and predicts which cluster they belong to.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `numpy`, `pandas`, `matplotlib`, `scikit-learn` (`KMeans`)

---

## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/](https://github.com/KiafAhmadKhan/)<your-repo-name>.git
cd <your-repo-name>
pip install numpy pandas matplotlib scikit-learn
python main.py

(Replace <your-repo-name> with your exact repository name and main.py with your actual .py filename.)


Example Output
Plaintext
Enter your annul income: 65000
enter your spending score: 80
the user belongs to cluster: 1


