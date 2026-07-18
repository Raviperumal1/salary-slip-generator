# 📄 Employee Salary Slip Generator

An automated payroll management tool built with **Streamlit** that allows users to search employee records and generate professional, downloadable PDF salary slips on demand.

---
```markdown
## 🏗 Project Structure

```text
salary_slip_app/
├── app.py              # Core Streamlit application & PDF logic
├── employees.csv       # Default payroll dataset
├── requirements.txt    # Project dependencies
└── README.md           # Documentation
```

---

## ⚡ Quick Start Guide

Follow these steps to initialize your environment and launch the application.

### 1. Environment Setup
It is recommended to use a virtual environment to isolate project dependencies.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
Ensure `pip` is up to date and install the required libraries for data handling and PDF generation.

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Launch the Application
Run the Streamlit server to open the interface in your default browser.

```bash
streamlit run app.py
```
*The application will typically be accessible at: `http://localhost:8501`*

---

## 🚀 Key Features

*   **Flexible Data Ingestion:** Utilizes a pre-loaded `employees.csv` by default, with support for custom CSV or Excel file uploads via the sidebar.
*   **Intuitive Search:** Locate employee records instantly using **Employee ID** or **Name** (supports partial, case-insensitive matches).
*   **Real-time Payroll Preview:** Displays a comprehensive breakdown including Basic Pay, HRA, DA, Bonus, PF, Tax, and the final Net Pay.
*   **Professional PDF Export:** High-fidelity PDF generation using the **ReportLab** engine for immediate download.

---

## 📊 Data Schema

To ensure compatibility, the source data should contain the following columns:

| Column | Description |
| :--- | :--- |
| **EmployeeID** | Unique identifier for each staff member |
| **EmployeeName** | Full name of the employee |
| **Department** | Assigned business unit or role |
| **Basic** | Core monthly salary |
| **HRA** | House Rent Allowance |
| **DA** | Dearness Allowance |
| **Bonus** | Additional performance-based pay |
| **PF** | Provident Fund (Deduction) |
| **Tax** | Statutory Tax (Deduction) |

---
*Developed for efficient HR Operations & Payroll Management.*
```