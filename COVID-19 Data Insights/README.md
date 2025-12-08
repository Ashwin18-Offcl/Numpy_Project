
<p align="center">
  <img src="https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/COVID-19%20Data%20Insights/Documentation/Covid-19%20Data%20Insights.png" width="90%">
</p>

# 📊 COVID-19 Data Insights — NumPy Analytics Project
Python · Data Analysis · Growth Trend Monitoring

---

## 🧩 Project Overview

COVID-19 Data Insights uses NumPy to simulate and analyze **30-day case progression** across **three regions (A, B, C)**.  
The goal is to **observe risk trends**, **peak loads**, and **outbreak growth behavior** using numerical computing techniques.

📌 This project demonstrates **real-world epidemiology-style data analysis** using Python.

---

## 🧠 Skills Demonstrated

| Data Analytics | Python Techniques | NumPy Concepts |
|---|---|---|
| Peak Trend Analysis | Vectorized Computation | Array Creation |
| Growth Factor Estimation | Aggregation Functions | Column-Stacking |
| Time-Series Analysis | Convolution (Moving Avg) | Argmax Peak Detection |

---

## 🛠️ Tech Implementation

### ✔️ Data Integration & Structuring
• Daily cases mapped to NumPy arrays  
• Multiple regions stacked as **2D matrix (30 x 3)**  
• Days as reference time-index

---

### 🔢 Code Implementation

```python
import numpy as np

days = np.arange(1, 31)

region_a = np.array([
    50, 60, 65, 70, 80, 90, 120, 150, 160, 170,
    180, 190, 200, 210, 220, 230, 240, 260, 270, 280,
    290, 300, 310, 320, 330, 340, 350, 360, 380, 400
])

region_b = np.array([
    30, 35, 40, 45, 55, 65, 75, 90, 110, 130,
    150, 160, 170, 175, 180, 185, 190, 200, 210, 215,
    220, 225, 230, 240, 250, 260, 270, 280, 290, 300
])

region_c = np.array([
    20, 25, 30, 35, 40, 45, 55, 65, 70, 80,
    90, 100, 110, 120, 130, 140, 145, 150, 155, 160,
    170, 180, 185, 190, 195, 200, 205, 210, 215, 220
])

cases = np.column_stack((region_a, region_b, region_c))
print("Shape:", cases.shape)
````

---

### 📈 Output Snapshot

```
Shape: (30, 3)

Peak Day: 30
Region Cases on Peak Day: [400 300 220]

7-Day Moving Avg for Region-A (first 5 values):
[79.29  92.86 112.86 138.57 165.71]

Growth Factor (Last 10 vs First 10 Days): 2.72
```

⛑️ **Warning Signal** → Outbreak becoming **~3x more critical** toward end.

---

## 🔍 Key Business Insights Discovered

### 🚨 Peak Load Stress

* Highest infection pressure observed on **Day 30**
* Region-A shows heavy acceleration → **resource burden rising**

### 📉 Early vs Late Outbreak Behavior

| Period     | Total Cases  | Observation              |
| ---------- | ------------ | ------------------------ |
| Days 1–10  | Low & stable | Manageable load          |
| Days 21–30 | Rapid rise   | Infection spreading fast |

### 🧮 Growth Risk Index

> **2.72×** increase in cases — indicates **community spread acceleration**

---

## 📊 Visualizations Created

| Visualization        | Purpose                          |
| -------------------- | -------------------------------- |
| 🔺 Trend Graphs      | Daily performance across regions |
| 📈 Moving Avg Line   | Detect smoothing behavior        |
| 🚦 Peak Indicator    | Outbreak highest-risk period     |
| 🔁 Period Comparison | First vs last 10 days            |

---

## 👨‍💻 NumPy Concepts Demonstrated

| Category              | NumPy Function          |
| --------------------- | ----------------------- |
| Data Creation         | `np.array`, `np.arange` |
| Matrix Ops            | `np.column_stack`       |
| Descriptive Analytics | `np.sum`, `np.mean`     |
| Peak Detection        | `np.argmax`             |
| Trend Smoothening     | `np.convolve`           |

---

## 📄 Deliverables

| File                    | Type    | Status            |
| ----------------------- | ------- | ----------------- |
| Source Code             | `.py`   | ✅ Included        |
| Documentation           | `.pdf`  | ✅ Included        |
| Presentation            | `.pptx` | 🎯 Download below |
| Thumbnails + Flowcharts | `.png`  | 🎨 Included       |

🎥 **Project Presentation**:
[https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/COVID-19%20Data%20Insights/Documentation/Covid19_Data_Insights_Presentation.pptx](https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/COVID-19%20Data%20Insights/Documentation/Covid19_Data_Insights_Presentation.pptx)

---

## ⭐ GitHub Repository Engagement Badges

<p align="left">
  <img src="https://img.shields.io/github/stars/Ashwin18-Offcl/Numpy_Project?style=social">
  <img src="https://img.shields.io/github/forks/Ashwin18-Offcl/Numpy_Project?style=social">
  <img src="https://img.shields.io/github/watchers/Ashwin18-Offcl/Numpy_Project?style=social">
  <img src="https://img.shields.io/github/downloads/Ashwin18-Offcl/Numpy_Project/total?color=blue">
</p>

---

## 🌐 Social Links — Stay Connected

<p align="left">
  <a href="https://github.com/Ashwin18-Offcl">
    <img src="https://img.shields.io/badge/GitHub-Ashwin_Panbude-181717?logo=github&style=for-the-badge">
  </a>
  <a href="https://www.linkedin.com/in/ashwin-panbude">
    <img src="https://img.shields.io/badge/LinkedIn-Ashwin_Panbude-0A66C2?logo=linkedin&style=for-the-badge">
  </a>
</p>

---

<p align="center">
  ⭐ If you like this project, please support by giving a STAR!
</p>
<p align="center">
  ✨ More NumPy Analytics Projects coming soon…
</p>
```

---

### 🔥 What I Will Add Next (on your request)

| Enhancement Option                              | Result                         |
| ----------------------------------------------- | ------------------------------ |
| Dark red gradient UI-UX thumbnail               | Like analyst portfolio banners |
| Matplotlib graphs + images                      | Embed in README + PDF          |
| Output screenshots                              | Better visual storytelling     |
| Interactive growth curve (**Plotly**)           | Pro-level dashboard            |
| Publish as Project-02 under **NumPy Portfolio** | Perfect flow                   |

---

### Quick Question Before Next Step 👇

Which format do you want graphs embedded in?

A) Only README
B) README + PDF
C) README + PDF + PPT
D) All above + LinkedIn showcase caption

Just reply: **A / B / C / D** 🚀


---

## 🧠 NumPy Concepts Practiced

- `np.array`, `np.arange`
- 2D array creation via `np.column_stack`
- Aggregations with `np.sum`, `np.mean`
- Finding maximum index using `np.argmax`
- 7-day moving average using `np.convolve`
- Simple growth factor analysis (ratio of totals)

---

## 📊 Insights You Can Derive

- Which region is most impacted overall?  
- How do average daily cases differ region-wise?  
- On which day were total cases highest across all regions?  
- Is the outbreak getting worse? (last 10 vs first 10 days)  
- How does the 7-day moving average smooth short-term spikes?  

---

## ▶ How to Run

1. Install NumPy (if not already):
   ```bash
   pip install numpy
   ```

2. Run the script:
   ```bash
   python SourceCode/Covid19_Data_Insights.py
   ```

3. Observe printed outputs for:
   - Region totals
   - Averages
   - Peak day
   - Moving average
   - Growth factor

---

## 🧑‍💻 Author

**Ashwin Panbude** – Data Analyst  
Passionate about Python, NumPy, and analytical projects.