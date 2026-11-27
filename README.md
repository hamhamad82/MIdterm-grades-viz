# 📊 Midterm Grade Distribution Visualizer

A Python automation pipeline that extracts midterm scores from raw PDFs (even when they contain scrambled Arabic/English text), converts them into a clean CSV, and generates a high-resolution histogram.

## 📖 The Story
When the midterm grades were released as PDFs, they came with a formatting nightmare: student names written in Arabic were jumbled up with the English numbers, and the PDF had no drawn table lines. Standard table extraction libraries (`pdfplumber.extract_tables()`) completely failed. 

This script uses a **Regex Anchor** strategy. By identifying that all empty grades end with the string `"N/A"`, it successfully anchors to the number immediately preceding it, completely bypassing the scrambled text.

## ✨ Features
- **Robust Text Parsing:** Extracts data using regex (`\s+(\d{1,2})\s+N/A`) to bypass mixed-language text corruption.
- **Data Pipeline:** Aggregates data from multiple PDFs (`midterm1.pdf`, `midterm2.pdf`, `midterm3.pdf`) into a single clean `midterm_scores.csv`.
- **Custom Visualization:** Generates a 1-grade-per-bin histogram (0–30) with Mean and Median overlays.
- **Headless Export:** Configured to save as a high-res PNG (`dpi=300`), making it perfect for server environments or report generation.

## 🚀 Setup & Usage

### 1. Requirements
Make sure you have Python installed, then install the dependencies:
`pip install pdfplumber pandas matplotlib`

### 2. Run the Extractor
Place your PDF files in the root directory and name them `midterm1.pdf`, `midterm2.pdf`, and `midterm3.pdf`. Then run:
`python extract.py`
*This will generate `midterm_scores.csv` in your folder.*

### 3. Generate the Visualization
Run the visualization script to generate the graph:
`python viz.py`
*This will save `midterm_distribution.png` in your folder.*

## 📁 File Structure
~~~text
numerical-viz/
│
├── midterm1.pdf               # Source data (not included in repo)
├── midterm2.pdf               # Source data (not included in repo)
├── midterm3.pdf               # Source data (not included in repo)
│
├── extract.py                 # PDF to CSV extraction script
├── viz.py                     # Histogram generation script
├── midterm_scores.csv         # Extracted data
└── midterm_distribution.png   # Final visualization
~~~

## 📈 Findings (From the extracted data)
- **Total Students:** ~515
- **Mean Score:** 17.6 / 30
- **Median Score:** 18.0 / 30
- **Distribution Note:** The data shows a bimodal distribution with massive spikes at **25** (36 students) and **30** (30 students), but a heavy left tail dragging the average down. 

## 📸 Visualization Preview
![Grade Distribution](midterm_distribution.png)

---
*Built with Python, pandas, and a healthy dose of regex.*
