
<p align="center">
  <img src="https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/Documentation/Numpy_Project%20Image.png" alt="NumPy Project Banner" width="80%">
</p>

<h1 align="center">📌 NumPy Project 01 – Array Basics Playground</h1>
<h3 align="center">🔍 Learn Arrays • Slice • Reshape • Analyze</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Library-NumPy-orange?logo=numpy" />
  <img src="https://img.shields.io/badge/Editor-VS%20Code-007ACC?logo=visualstudiocode" />
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen" />
</p>

---

## 🧭 Quick Access

- 📄 **Complete Project Report (PDF):**  
  👉 [View / Download – Complete Project Overview](https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/Documentation/Complete%20Project%20Overview.pdf)

- 📦 **Documentation & Portfolio Pack (PDF + PPT + Images):**  
  👉 [Open NumPy Project 01 Portfolio Pack Folder](https://github.com/Ashwin18-Offcl/Numpy_Project/tree/master/Documentation/NumPy_Project01_Portfolio_Pack)

---

## 🎯 Objective (Lakshya)

- Understand **NumPy array basics** (1D array operations)
- Perform **slicing, indexing & reshaping** on arrays
- Learn **vectorized operations** for fast numerical computation
- Apply **Boolean indexing** for smart data filtering  
- Build a **portfolio-ready** NumPy mini-project for GitHub & interviews

---

## 📖 Introduction (परिचय)

NumPy Python ka ek powerful library hai jo **numerical computing** ke liye use hota hai.  
Is project ke through hum:

- Arrays ka structure samjhte hain  
- Unpe slicing, reshaping aur filtering apply karte hain  
- Aur dekhte hain ki **loops se zyada fast** vectorized operations kaise hote hain ✔️  

Yeh project **foundational step** hai un sabhi learners ke liye jo Data Analytics, Machine Learning, ya Data Science me aage badhna chahte hain.

---

## 🧱 Tech Stack

| Tool / Tech   | Purpose                             |
|---------------|--------------------------------------|
| Python 3.10+  | Core programming language           |
| NumPy         | Array & mathematical computations   |
| VS Code       | Code editor & environment           |
| Git & GitHub  | Version control & portfolio hosting |

---

## 🧠 NumPy Concepts Used

- ✅ Array Creation (`np.array`)
- ✅ Shape & Size Attributes (`.shape`, `.size`)
- ✅ Slicing & Indexing (`array[start:end]`)
- ✅ Reshaping Arrays (`.reshape()`)
- ✅ Vectorized Computation (`array * 2`, `array + 10`, etc.)
- ✅ Boolean Filtering (`array[array > 25]`)

---

## 🖼️ Project Visuals

- 🎨 **Project Banner:**  
  Used at the top of this README (GitHub automatically shows it)

- 📊 **Detailed Documentation & Visuals:**  
  All PDF, PPT, and images available here:  
  👉 [NumPy Project 01 Portfolio Pack](https://github.com/Ashwin18-Offcl/Numpy_Project/tree/master/Documentation/NumPy_Project01_Portfolio_Pack)

---

## 🔁 Workflow / Flowchart (Logical Steps)

```mermaid
flowchart TD
    A[Start] --> B[Create NumPy Array]
    B --> C[Check Shape & Size]
    C --> D[Slice Required Elements]
    D --> E[Reshape into Column Matrix]
    E --> F[Apply Vectorized Operations]
    F --> G[Filter Values using Boolean Condition]
    G --> H[Print Output & Analyze Results]
````

---

## 🧪 Source Code (Core Logic)

```python
import numpy as np

# 1️⃣ Create a NumPy array
array_1 = np.array([10, 20, 30, 40, 50])
print("Original Array:", array_1)

# 2️⃣ Check array shape and size
print("Shape:", array_1.shape)
print("Size:", array_1.size)

# 3️⃣ Slice elements (2nd to 4th)
print("Sliced Array:", array_1[1:4])

# 4️⃣ Reshape array (1x5 → 5x1)
reshaped_array = array_1.reshape(5, 1)
print("\nReshaped Array (5x1):\n", reshaped_array)

# 5️⃣ Vectorized operation – multiply all elements by 2
multiplied_array = array_1 * 2
print("\nArray after Multiplying by 2:", multiplied_array)

# 6️⃣ Boolean indexing – values greater than 25
filtered_array = array_1[array_1 > 25]
print("\nValues greater than 25:", filtered_array)
```

---

## 📊 Output Review (Nikalne Wala Result)

Example Terminal Output:

```text
Original Array: [10 20 30 40 50]
Shape: (5,)
Size: 5
Sliced Array: [20 30 40]

Reshaped Array (5x1):
 [[10]
 [20]
 [30]
 [40]
 [50]]

Array after Multiplying by 2: [20 40 60 80 100]

Values greater than 25: [30 40 50]
```

🔍 **Key Observations:**

* Array indexing & slicing se hum **specific range** ke values nikal sakte hain
* Reshaping se 1D array ko **matrix form** me convert karna easy hai
* Vectorized operations har element par **one-shot me** apply ho jate hain
* Boolean filter se sirf **condition-match hone wale elements** milte hain

---

## 🧩 Findings & Insights

* ⚡ **Vectorization > Loops** for numerical operations – faster & cleaner code
* 📐 Arrays ko easily **reshape** kiya ja sakta hai according to model/input needs
* 🧹 Boolean filtering se **data cleaning & subsetting** bahut asaan ho jata hai
* 📊 Yehi concepts aage chal kar **Pandas, ML models & data pipelines** me use hote hain

---

## 🏁 Summary / Conclusion

NumPy arrays:

* 🔹 Fast, flexible & memory-efficient hote hain
* 🔹 Real-world data processing ke liye **backbone** ka kaam karte hain
* 🔹 Is project ne aapko array **creation → manipulation → analysis** ka poora flow dikhaya

Yeh project **Data Analytics & Machine Learning** ke liye ek perfect starting point hai 🚀

---

## 🚀 Future Enhancements

* 📈 Visualize results using **Matplotlib / Seaborn**
* 🧮 Add more complex operations (mean, std, variance, etc.)
* 📂 Work with **2D / 3D arrays** (matrices & tensors)
* 🧠 Link this with a **small ML model** as next step

---

## 📚 Related Documentation

* 📄 **Complete Project Overview (PDF):**
  👉 [Open PDF on GitHub](https://github.com/Ashwin18-Offcl/Numpy_Project/blob/master/Documentation/Complete%20Project%20Overview.pdf)

* 📦 **NumPy Project 01 Portfolio Pack:**
  👉 [Documentation + PPT + Images](https://github.com/Ashwin18-Offcl/Numpy_Project/tree/master/Documentation/NumPy_Project01_Portfolio_Pack)

---

## 🧑‍💻 Author

**Ashwin Panbude** – Data Analyst
📍 India

✨ Passionate about:
`Data Analytics` • `Machine Learning` • `Python Automation`

* 🔗 **LinkedIn:** *www.linkedin.com/in/ashwin-panbude-27b824253*

---

### ⭐ If you like this project — please ⭐ the repo & share feedback!

> *“Small consistent projects like this build a strong Data Analyst mindset.”*


