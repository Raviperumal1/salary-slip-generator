"""
Employee Salary Slip Generator
--------------------------------
A Streamlit web app that:
  1. Loads employee payroll data from CSV/Excel
  2. Lets the user search by Employee ID or Name
  3. Generates and displays a salary slip
  4. Provides a PDF download of the slip
"""

import io
from datetime import datetime

import pandas as pd
import streamlit as st
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
)

# ----------------------------------------------------------------------
# App config
# ----------------------------------------------------------------------
st.set_page_config(page_title="Salary Slip Generator", page_icon="🧾", layout="centered")

COMPANY_NAME = "ZenFuture Technologies Private Limited"
DEFAULT_DATA_FILE = "employees.csv"

REQUIRED_COLUMNS = [
    "EmployeeID", "EmployeeName", "Department",
    "Basic", "HRA", "DA", "Bonus", "PF", "Tax"
]


# ----------------------------------------------------------------------
# Data loading
# ----------------------------------------------------------------------
@st.cache_data
def load_default_data():
    return pd.read_csv(DEFAULT_DATA_FILE)


def load_uploaded_data(uploaded_file):
    if uploaded_file.name.endswith(".csv"):
        return pd.read_csv(uploaded_file)
    else:
        return pd.read_excel(uploaded_file)


def validate_columns(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    return missing


# ----------------------------------------------------------------------
# Salary calculations
# ----------------------------------------------------------------------
def compute_salary(row):
    earnings = float(row["Basic"]) + float(row["HRA"]) + float(row["DA"]) + float(row["Bonus"])
    deductions = float(row["PF"]) + float(row["Tax"])
    net_pay = earnings - deductions
    return earnings, deductions, net_pay


# ----------------------------------------------------------------------
# PDF generation
# ----------------------------------------------------------------------
def generate_pdf(row):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4,
        topMargin=20 * mm, bottomMargin=20 * mm,
        leftMargin=20 * mm, rightMargin=20 * mm
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleStyle", parent=styles["Heading1"], alignment=1, fontSize=16
    )
    sub_style = ParagraphStyle(
        "SubStyle", parent=styles["Normal"], alignment=1, textColor=colors.grey
    )

    earnings, deductions, net_pay = compute_salary(row)
    period = datetime.now().strftime("%B %Y")

    elements = []
    elements.append(Paragraph(COMPANY_NAME, title_style))
    elements.append(Paragraph(f"Salary Slip - {period}", sub_style))
    elements.append(Spacer(1, 10 * mm))

    # Employee details table
    emp_info = [
        ["Employee ID", str(row["EmployeeID"]), "Employee Name", str(row["EmployeeName"])],
        ["Department", str(row["Department"]), "Pay Period", period],
    ]
    emp_table = Table(emp_info, colWidths=[35 * mm, 55 * mm, 35 * mm, 45 * mm])
    emp_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
    ]))
    elements.append(emp_table)
    elements.append(Spacer(1, 8 * mm))

    # Earnings & Deductions table
    salary_data = [
        ["Earnings", "Amount (₹)", "Deductions", "Amount (₹)"],
        ["Basic", f'{float(row["Basic"]):,.2f}', "Provident Fund", f'{float(row["PF"]):,.2f}'],
        ["HRA", f'{float(row["HRA"]):,.2f}', "Tax", f'{float(row["Tax"]):,.2f}'],
        ["DA", f'{float(row["DA"]):,.2f}', "", ""],
        ["Bonus", f'{float(row["Bonus"]):,.2f}', "", ""],
        ["Gross Earnings", f'{earnings:,.2f}', "Total Deductions", f'{deductions:,.2f}'],
    ]
    salary_table = Table(salary_data, colWidths=[40 * mm, 30 * mm, 40 * mm, 30 * mm])
    salary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E4053")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#f0f0f0")),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("ALIGN", (3, 0), (3, -1), "RIGHT"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
    ]))
    elements.append(salary_table)
    elements.append(Spacer(1, 10 * mm))

    # Net pay
    net_style = ParagraphStyle(
        "NetStyle", parent=styles["Heading2"], alignment=1,
        textColor=colors.HexColor("#1B5E20")
    )
    elements.append(Paragraph(f"Net Pay: ₹ {net_pay:,.2f}", net_style))
    elements.append(Spacer(1, 15 * mm))

    footer_style = ParagraphStyle(
        "FooterStyle", parent=styles["Normal"], alignment=1,
        fontSize=8, textColor=colors.grey
    )
    elements.append(Paragraph(
        "This is a system-generated salary slip and does not require a signature.",
        footer_style
    ))

    doc.build(elements)
    buffer.seek(0)
    return buffer


# ----------------------------------------------------------------------
# UI
# ----------------------------------------------------------------------
st.title("🧾 Employee Salary Slip Generator")

with st.sidebar:
    st.header("Data Source")
    uploaded_file = st.file_uploader("Upload payroll file (CSV/Excel)", type=["csv", "xlsx", "xls"])
    st.caption("If no file is uploaded, the pre-loaded sample data is used.")

# Load data
try:
    if uploaded_file is not None:
        df = load_uploaded_data(uploaded_file)
    else:
        df = load_default_data()
except Exception as e:
    st.error(f"Could not read the file: {e}")
    st.stop()

missing_cols = validate_columns(df)
if missing_cols:
    st.error(f"The data is missing required columns: {', '.join(missing_cols)}")
    st.stop()

st.success(f"Loaded payroll data for {len(df)} employee(s).")

# Search
st.subheader("Search Employee")
search_term = st.text_input("Enter Employee ID or Name")

if search_term:
    mask = (
        df["EmployeeID"].astype(str).str.contains(search_term, case=False, na=False)
        | df["EmployeeName"].astype(str).str.contains(search_term, case=False, na=False)
    )
    results = df[mask]
else:
    results = df

if results.empty:
    st.warning("No matching employee found.")
    st.stop()

# Select employee from filtered results
options = results.apply(lambda r: f'{r["EmployeeID"]} - {r["EmployeeName"]}', axis=1).tolist()
selected_option = st.selectbox("Select Employee", options)

selected_id = selected_option.split(" - ")[0]
selected_row = df[df["EmployeeID"].astype(str) == selected_id].iloc[0]

# ----------------------------------------------------------------------
# Display salary slip
# ----------------------------------------------------------------------
st.subheader("Salary Slip")

earnings, deductions, net_pay = compute_salary(selected_row)
period = datetime.now().strftime("%B %Y")

col1, col2 = st.columns(2)
with col1:
    st.markdown(f"**Employee ID:** {selected_row['EmployeeID']}")
    st.markdown(f"**Department:** {selected_row['Department']}")
with col2:
    st.markdown(f"**Employee Name:** {selected_row['EmployeeName']}")
    st.markdown(f"**Pay Period:** {period}")

st.markdown("---")

earn_col, deduct_col = st.columns(2)
with earn_col:
    st.markdown("**Earnings**")
    st.table(pd.DataFrame({
        "Component": ["Basic", "HRA", "DA", "Bonus"],
        "Amount (₹)": [
            selected_row["Basic"], selected_row["HRA"],
            selected_row["DA"], selected_row["Bonus"]
        ]
    }))
    st.markdown(f"**Gross Earnings: ₹ {earnings:,.2f}**")

with deduct_col:
    st.markdown("**Deductions**")
    st.table(pd.DataFrame({
        "Component": ["Provident Fund", "Tax"],
        "Amount (₹)": [selected_row["PF"], selected_row["Tax"]]
    }))
    st.markdown(f"**Total Deductions: ₹ {deductions:,.2f}**")

st.markdown("---")
st.markdown(f"### Net Pay: ₹ {net_pay:,.2f}")

# ----------------------------------------------------------------------
# PDF download
# ----------------------------------------------------------------------
pdf_buffer = generate_pdf(selected_row)
st.download_button(
    label="⬇️ Download Salary Slip as PDF",
    data=pdf_buffer,
    file_name=f"SalarySlip_{selected_row['EmployeeID']}_{datetime.now().strftime('%Y%m')}.pdf",
    mime="application/pdf"
)
