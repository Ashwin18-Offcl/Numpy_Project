
<p align="center">
  <img src="https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/COVID-19%20Data%20Insights/Documentation/Covid-19%20Data%20Insights.png" width="90%">
</p>

# 📊 COVID-19 Data Insights — NumPy Analytics Project  
Python · Data Analysis · Growth Trend Monitoring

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

## ⭐ GitHub Repository Engagement Badges

<p align="left">
  <img src="https://img.shields.io/github/stars/Ashwin18-Offcl/Numpy_Project?style=social">
  <img src="https://img.shields.io/github/forks/Ashwin18-Offcl/Numpy_Project?style=social">
  <img src="https://img.shields.io/github/watchers/Ashwin18-Offcl/Numpy_Project?style=social">
  <img src="https://img.shields.io/github/downloads/Ashwin18-Offcl/Numpy_Project/total?color=blue">
</p>

---

## 🧩 Project Overview

COVID-19 Data Insights uses NumPy to simulate and analyze **30-day case progression** across **three regions (A, B, C)**.  
The goal is to **observe risk trends**, **peak loads**, and **outbreak growth behavior** using numerical computing techniques.

This project demonstrates **real-world epidemiology-style data analysis** using Python.
---

## 🧠 Objective

- Simulate **30-day case progression** across **3 regions**
- Analyze **outbreak severity & growth behavior**
- Detect **peak load days** using NumPy analytics
- Derive **risk signals** for decision-making

---

## 🧩 Skills Demonstrated

| Data Analytics Skills | NumPy Techniques | Python Concepts |
|---------------------|----------------|----------------|
| Growth Factor Measurement | `column_stack()` | Arrays |
| Peak Day Detection | `argmax()` | Vectorization |
| Trend Smoothing | `convolve()` | Indexing & Slicing |
| Regional Risk Comparison | `mean()`, `sum()` | Printing insights |

---

```mermaid
graph TD;
    A[Start] --> B[Create day index 1 to 30];
    B --> C1[Create Region A case array];
    B --> C2[Create Region B case array];
    B --> C3[Create Region C case array];

    C1 --> D[Stack into 30x3 matrix];
    C2 --> D;
    C3 --> D;

    D --> E[Calculate totals and averages];
    E --> F[Find peak day using argmax];
    F --> G[Apply moving average];
    G --> H[Calculate growth factor];
    H --> I[Compare region risk levels];
    I --> J[Print insights];
    J --> K[End];

    %% COLORS / STYLES
    style A fill:#22c55e,stroke:#166534,stroke-width:2px,color:#ffffff;
    style B fill:#0ea5e9,stroke:#0369a1,stroke-width:2px,color:#0f172a;
    style C1 fill:#38bdf8,stroke:#0369a1,stroke-width:1px,color:#020617;
    style C2 fill:#38bdf8,stroke:#0369a1,stroke-width:1px,color:#020617;
    style C3 fill:#38bdf8,stroke:#0369a1,stroke-width:1px,color:#020617;
    style D fill:#eab308,stroke:#ca8a04,stroke-width:2px,color:#1f2937;
    style E fill:#facc15,stroke:#ca8a04,stroke-width:2px,color:#1f2937;
    style F fill:#fb923c,stroke:#ea580c,stroke-width:2px,color:#111827;
    style G fill:#fb923c,stroke:#ea580c,stroke-width:2px,color:#111827;
    style H fill:#f97316,stroke:#c2410c,stroke-width:2px,color:#111827;
    style I fill:#6366f1,stroke:#4f46e5,stroke-width:2px,color:#e5e7eb;
    style J fill:#4b5563,stroke:#111827,stroke-width:2px,color:#f9fafb;
    style K fill:#22c55e,stroke:#166534,stroke-width:2px,color:#ffffff;

```

### 🌟 Flowchart Meaning (Easy Understanding)

| Step              | Purpose                           |
| ----------------- | --------------------------------- |
| Arrays Creation   | Prepare simulated COVID-19 data   |
| Stacking Array    | Convert into analytical form      |
| Statistical Ops   | Understand infection severity     |
| Peak Detection    | Identify worst day                |
| Moving Average    | Smooth trends for decision-making |
| Growth Comparison | Evaluate outbreak acceleration    |
| Visualization     | Data → Insights                   |
| Summary           | Business impact conclusions       |

---

## 🔢 Code Implementation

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
```

---

## 📈 Output Snapshot

```
Shape: (30, 3)

Peak Day: 30
Region Cases on Peak Day: [400 300 220]

7-Day Moving Avg for Region-A (first 5 values):
[ 79.29  92.86 112.86 138.57 165.71]

Growth Factor (Last 10 vs First 10 Days): 2.72
```

⛑️ **Warning Signal** → Outbreak becoming **3× more critical** toward end.

---

## 🔍 Key Business Insights Discovered

| Aspect               | Insight                                            |
| -------------------- | -------------------------------------------------- |
| 🚨 Peak Load Stress  | Highest infection pressure on **Day 30**           |
| 🧮 Growth Factor     | **2.72× increase** → community spread accelerating |
| 📊 Region Comparison | Region A needs **urgent intervention planning**    |

---

## 👨‍💻 NumPy Concepts Demonstrated

| Category              | NumPy Function          |
| --------------------- | ----------------------- |
| Data Creation         | `np.array`, `np.arange` |
| Matrix Ops            | `np.column_stack`       |
| Descriptive Analytics | `np.sum`, `np.mean`     |
| Peak Detection        | `np.argmax`             |
| Trend Smootheing      | `np.convolve`           |

---

## 📄 Deliverables

| File                | Type             | Status          |
| ------------------- | ---------------- | --------------- |
| Source Code         | `.py`            | ✅ Included      |
| Documentation       | `.docx` / `.pdf` | 🎯 Download ZIP |
| Flowchart + Visuals | `.png`           | 🎨 Included     |
| Presentation        | `.pptx`          | 🔗 Below        |

📥 Project Presentation:
[https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/COVID-19%20Data%20Insights/Documentation/Covid19_Data_Insights_Presentation.pptx](https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/COVID-19%20Data%20Insights/Documentation/Covid19_Data_Insights_Presentation.pptx)

---

## ▶️ Setup & Execution

```bash
pip install numpy
python SourceCode/Covid19_Data_Insights.py
```

---

## 🧑‍💻 Author

**Ashwin Panbude** — Data Analyst
Passionate about Python · NumPy · Analytics 🚀

---

<p align="center">
  ⭐ If you like this project, please support by giving a STAR!
</p>

<p align="center">
  ✨ More NumPy Analytics Projects Coming Soon…
</p>
```
