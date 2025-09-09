# Day 1 — Absolute Basics for AI/ML (NumPy, Pandas, Matplotlib)

Hi! Follow these steps exactly. Copy–paste the commands as shown.

---

## 0) Check that Python is installed
Open a terminal (Command Prompt/PowerShell on Windows; Terminal on Mac/Linux) and run:

```
python --version
```
If that fails, try:
```
python3 --version
```

You should see something like `Python 3.10.x` or higher.

---

## 1) Create and enter the project folder
Pick a location you like (e.g., Desktop or Documents), then run:

**Windows (PowerShell or CMD):**
```
mkdir ai_ml_day1
cd ai_ml_day1
```

**Mac/Linux:**
```
mkdir -p ai_ml_day1
cd ai_ml_day1
```

---

## 2) Create a virtual environment (keeps your packages clean)
**Windows:**
```
python -m venv .venv
```

**Mac/Linux:**
```
python3 -m venv .venv
```

---

## 3) Activate the virtual environment
**Windows (PowerShell):**
```
.venv\Scripts\Activate.ps1
```
If PowerShell blocks it, use CMD instead:
```
.venv\Scripts\activate.bat
```

**Mac/Linux:**
```
source .venv/bin/activate
```

> After activation, your prompt will start with `(.venv)`.

---

## 4) Install required libraries
Run:
```
pip install -r requirements.txt
```

This installs: `numpy`, `pandas`, `matplotlib`.

---

## 5) Understand the folder structure
After unzipping, you will have:
```
ai_ml_day1/
  ├─ data/
  │   └─ students.csv
  ├─ day1_numpy.py
  ├─ day1_pandas.py
  ├─ day1_matplotlib.py
  └─ requirements.txt
```

---

## 6) Run NumPy basics
Run:
```
python day1_numpy.py
```
**Expected key outputs (numbers may differ if you change arrays):**
- Shape, mean, sum of a 1D array
- A 2D matrix and its transpose
- Matrix multiplication result

If you see those, NumPy is working correctly.

---

## 7) Run Pandas basics
Run:
```
python day1_pandas.py
```
You should see:
- The table loaded from `data/students.csv`
- Summary stats (count, mean, std, min, max)
- Top 3 students by marks
- A new file `data/top3.csv` created

Open `data/top3.csv` to confirm it was written.

---

## 8) Run Matplotlib basics (plots)
Run:
```
python day1_matplotlib.py
```
You should see a bar chart window. Also check a saved image:
```
students_marks.png
```
in the project folder.

> If the window doesn't appear on your system, no problem: just open the saved image file.

---

## 9) Common issues & fixes
- **`pip: command not found`** → Use `python -m pip install ...` (or `python3 -m pip ...` on Mac/Linux).
- **Virtual environment won't activate on Windows PowerShell** → Use CMD: `.venv\Scripts\activate.bat`
- **`ModuleNotFoundError`** → Make sure the venv is active and `pip install -r requirements.txt` ran successfully.

---

## 10) You're done with Day 1!
You now know:
- How to set up a clean Python environment
- NumPy array operations
- Pandas for reading CSVs and basic analysis
- Matplotlib to visualize and save plots

**Next (Day 2):** We'll build a real ML model (Spam Classifier).# spam_classifier
