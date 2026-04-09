# 🧹 Data Cleaning and Preprocessing

This project focuses on **cleaning and preprocessing raw datasets** using Python and Pandas.  
It performs essential data preparation tasks — handling missing values, removing duplicates, fixing text inconsistencies, standardizing date formats, and ensuring clean, analysis-ready data.

---

## 📋 Project Overview

Raw datasets often contain inconsistencies, missing data, or formatting issues that hinder analysis.  
This project demonstrates how to systematically clean and standardize such data for downstream tasks like visualization, analytics, or machine learning.

---

## 🧾 Features

✅ Detect and handle missing values (`.isnull()`, `.ffill()`, `.dropna()`)  
✅ Remove duplicate rows using `.drop_duplicates()`  
✅ Standardize inconsistent text fields (e.g., gender, country names)  
✅ Convert dates to consistent format (`dd-mm-yyyy`)  
✅ Rename columns to lowercase with underscores for uniformity  
✅ Fix incorrect data types (e.g., numeric, datetime)  
✅ Generate a clean and structured dataset ready for use  

---

## ⚙️ Tech Stack

- **Language:** Python  
- **Libraries:** pandas, numpy  

---

## 📂 Files Included

| File | Description |
|------|--------------|
| `dataset.csv` | Raw dataset before cleaning |
| `datapreprocess.py` | Python script for data cleaning |
| `dataset_cleaned.csv` | Final cleaned dataset |
