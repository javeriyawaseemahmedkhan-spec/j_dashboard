# 🍛 Indian Food 101 | Data Analysis Project

<p align="center">
  <img src="https://img.shields.io/badge/Python-Data%20Analysis-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?style=for-the-badge&logo=pandas" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit" />
</p>

<p align="center">
  <b>Exploring Indian Food Recipes Through Data Analysis</b>
</p>

---

## 📌 About The Project

This project explores the **Indian Food 101 Dataset** using Python. It focuses on understanding Indian food recipes, categories, diet types, flavor profiles, preparation time, and cooking time.

An interactive dashboard was also developed using **Streamlit** to present the findings through visualizations.

## 📂 Dataset Overview

| Detail | Information |
|---|---|
| Dataset Name | Indian Food 101 |
| Source | Kaggle |
| Creator | Neha Prabhavalkar |
| Total Records | 255 |
| Total Columns | 9 |
| Data Types | 7 Categorical, 2 Numerical |

### 📋 Dataset Features

- 🍽️ `name` – Food name
- 🥗 `ingredients` – Recipe ingredients
- 🌱 `diet` – Vegetarian / Non-Vegetarian
- ⏱️ `prep_time` – Preparation time
- 🍳 `cook_time` – Cooking time
- 🌶️ `flavor_profile` – Food flavor
- 🍴 `course` – Food category
- 📍 `state` – Indian state
- 🌏 `region` – Geographical region

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly Express | Interactive charts |
| Streamlit | Dashboard development |

## 🧹 Data Cleaning & Preprocessing

The following steps were performed:

- Checked missing values.
- Handled missing region values using `Unknown`.
- Replaced unspecified flavor profiles with `Unknown`.
- Checked duplicate records (0 duplicates found).
- Treated invalid `-1` time values as missing.
- Used median imputation for missing time values.
- Detected outliers using the IQR method.

## 🔍 Research Questions

1. Which food course is the most common?
2. Which diet type is most common?
3. Which flavor profile is most popular?
4. What is the average preparation time?
5. What is the average cooking time?
6. Is there a relationship between preparation and cooking time?
7. Which food course has the highest average cooking time?
8. How does cooking time differ between vegetarian and non-vegetarian recipes?

## 📊 Key Findings

| Analysis | Result |
|---|---|
| 🍽️ Most Common Course | Main Course (129) |
| 🥗 Most Common Diet | Vegetarian (226) |
| 🌶️ Most Common Flavor | Spicy (133) |
| ⏱️ Average Preparation Time | 32.40 Minutes |
| 🍳 Average Cooking Time | 37.93 Minutes |
| 📈 Correlation | 0.115 |
| 🍰 Highest Average Cooking Time | Dessert (46.12 Minutes) |

### 🥗 Cooking Time by Diet

- Vegetarian: **38.11 minutes**
- Non-Vegetarian: **36.55 minutes**

## 📈 Interactive Dashboard

Explore the project through the live Streamlit dashboard.

<p align="center">
  <a href="https://jdashboardgit-3xtozmsm5gdxvhtvamd5c4.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀%20View%20Live%20Dashboard-Click%20Here-FF4B4B?style=for-the-badge" />
  </a>
</p>

## 🎯 Conclusion

This project helped identify useful patterns in Indian food recipes. The analysis shows that vegetarian recipes are the most common, spicy is the leading flavor, and desserts have the highest average cooking time.

The interactive dashboard makes these insights easier to explore and understand.

---

<p align="center">
  <b>✨ Turning Food Data into Meaningful Insights ✨</b>
  <br/>
  <i>Indian Food 101 | Python Data Analysis Project</i>
</p>
