import re
import streamlit as st

st.set_page_config(page_title="PDA CV Generator", page_icon="📄", layout="wide")

# PDA reference: SQA PDA in Book-keeping, SCQF Level 7, leaflet DD6852.
# Three mandatory units; 24 SCQF credit points.
PDA_UNITS = [
    {
        "unit": "Recording Financial Information (F7JV 34) OR Recording Financial Transactions (F847 33)",
        "terms": ["double-entry bookkeeping", "double entry", "trial balance", "vat return", "vat returns", "bookkeeping", "recording financial transactions"],
        "cv": "Knowledge of double-entry bookkeeping, recording financial transactions, extracting a trial balance and preparing VAT returns."
    },
    {
        "unit": "Using Financial Accounting Software (F7JP 34)",
        "terms": ["accounting software", "financial accounting software", "accounting reports", "financial reports", "accounting system"],
        "cv": "Knowledge and skills in using financial accounting software to prepare and produce accounting reports."
    },
    {
        "unit": "Payroll (H4J9 34)",
        "terms": ["payroll", "payroll processing", "payroll calculations", "payroll software", "payroll procedures"],
        "cv": "Knowledge of basic payroll calculations and procedures, and use of payroll software to process payroll."
    },
]

RELATED = {
    "Bank reconciliation": ["bank reconciliation", "bank reconciliations", "reconcile bank"],
    "Purchase ledger / accounts payable": ["purchase ledger", "accounts payable", "supplier invoices"],
    "Sales ledger / accounts receivable": ["sales ledger", "accounts receivable", "customer invoices"],
    "Invoice processing": ["invoice processing", "process invoices", "invoicing"],
    "Credit control": ["credit control", "credit controller"],
    "Month-end": ["month end", "month-end", "period end", "period-end"],
    "Excel": ["excel", "spreadsheet", "spreadsheets"],
    "Sage": ["sage"],
    "Xero": ["xero"],
    "QuickBooks": ["quickbooks"],
    "Financial reporting": ["financial reporting", "financial statements"],
    "Management accounting": ["management accounting", "cost accounting", "budgeting"],
    "Taxation": ["taxation", "tax compliance", "tax calculations"],
    "Audit": ["audit", "auditing"],
    "Data analysis": ["data analysis", "data analytics"],
    "Python": ["python"],
    "SQL": ["sql"],
}

def esc(s):
    table = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
             "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
             "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(table.get(c, c) for c in str(s))

def make_tex(name, location, email, phone, profile, skills, evidence):
    bullets = "\n".join(r"\item " + esc(x) for x in skills if x.strip())
    return r"""\documentclass[10pt,a4paper]{article}
\usepackage[margin=1.55cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{xcolor}
\usepackage{titlesec}
\definecolor{navy}{HTML}{17365D}
\titleformat{\section}{\large\bfseries\color{navy}}{}{0em}{}[\titlerule]
\setlist[itemize]{leftmargin=*,nosep}
\pagestyle{empty}
\begin{document}
\begin{center}
{\LARGE\bfseries """ + esc(name) + r"""}\\[3pt]
""" + esc(location) + r""" \quad """ + esc(phone) + r""" \quad
\href{mailto:""" + esc(email) + r"""}{""" + esc(email) + r"""}\\
\href{https://www.linkedin.com/in/alastairmcbride}{LinkedIn}
\end{center}
\section*{Professional Profile}
""" + esc(profile) + r"""
\section*{Key Skills}
\begin{itemize}
""" + bullets + r"""
\end{itemize}
\section*{Education}
\textbf{BAcc (Hons) Accounting} \hfill 2021--2025\\
University of the West of Scotland, Paisley\\
Financial reporting, management accounting, taxation, audit principles,
accounting information systems and data analysis.
\section*{Professional Qualification}
\textbf{SQA Professional Development Award (PDA) in Book-keeping}\\
Group Award G8XN 47 \quad SCQF Level 7 \quad 24 SCQF credit points\\
Three mandatory units: Recording Financial Information or Recording Financial
Transactions; Using Financial Accounting Software; Payroll.
\section*{Additional Training}
Xero Advisor Certification; training in Sage, Xero and QuickBooks.
\section*{Additional Candidate Evidence}
""" + esc(evidence) + r"""
\end{document}
"""

st.title("PDA + Job Advert CV Generator")
st.caption("Paste a vacancy, match it against the SQA PDA reference, review the evidence and download LaTeX.")

with st.sidebar:
    st.header("Candidate details")
    name = st.text_input("Name", "Alastair McBride")
    location = st.text_input("Location", "Scottish Borders")
    email = st.text_input("Email", "amcb.home@gmail.com")
    phone = st.text_input("Phone", "07995 780953")
    st.divider()
    st.write("Reference qualification")
    st.write("SQA PDA in Book-keeping — G8XN 47, SCQF Level 7")
    st.caption("The PDA unit descriptions are embedded in this prototype. The original brochure can also be stored in the GitHub repository.")

advert = st.text_area("1. Paste the complete job advert", height=260,
                      placeholder="Paste job title, responsibilities and person specification...")
profile = st.text_area(
    "2. Professional profile (editable)",
    "Accounting graduate with a BAcc (Hons) in Accounting and an SQA Professional Development Award in Book-keeping (SCQF Level 7). Academic grounding in financial reporting, management accounting, taxation and audit principles, alongside bookkeeping, financial accounting software and payroll training. Analytical and detail-oriented, with an interest in accurate financial records and efficient accounting processes.",
    height=110)
evidence = st.text_area(
    "3. Candidate evidence (edit to keep it accurate)",
    "Xero Advisor Certification; training in Sage, Xero and QuickBooks. Stock counting experience involving accurate recording, systematic checking and handheld systems.",
    height=100)
st.caption("Only include practical duties you have actually performed.")

if st.button("Analyse advert and match PDA skills", type="primary", disabled=not advert.strip()):
    txt = re.sub(r"\s+", " ", advert.lower())
    units, related = [], []
    for unit in PDA_UNITS:
        hits = [term for term in unit["terms"] if term in txt]
        if hits:
            units.append((unit, hits))
    for label, terms in RELATED.items():
        hits = [term for term in terms if term in txt]
        if hits:
            related.append((label, hits))
    st.session_state["units"] = units
    st.session_state["related"] = related
    st.session_state["profile"] = profile
    st.session_state["evidence"] = evidence

if "units" in st.session_state:
    units, related = st.session_state["units"], st.session_state["related"]
    st.subheader("4. Job-to-PDA match")
    if units:
        st.success(f"{len(units)} PDA unit areas matched")
        for unit, hits in units:
            with st.expander(unit["unit"], expanded=True):
                st.write("Advert terms: " + ", ".join(hits))
                st.write("Suggested CV wording: " + unit["cv"])
    else:
        st.info("No direct PDA unit terms detected. Review the advert and qualification manually.")
    st.subheader("Other advert keywords")
    st.write(", ".join(label for label, _ in related) if related else "No additional recognised terms found.")
    st.warning("A keyword match is not proof of professional experience. The PDA is qualification evidence; employment claims must be verified separately.")

    suggested = [unit["cv"] for unit, _ in units]
    suggested += [
        "BAcc (Hons) academic grounding in financial reporting, management accounting, taxation and audit.",
        "Xero Advisor Certification; training in Sage, Xero and QuickBooks."
    ]
    suggested += ["Advert relevance: " + label for label, _ in related]
    skills_text = st.text_area("5. Review and edit key skills", "\n".join(suggested), height=180)
    skills = [line.strip().lstrip("•- ").strip() for line in skills_text.splitlines() if line.strip()]
    tex = make_tex(name, location, email, phone, st.session_state["profile"], skills, st.session_state["evidence"])
    st.subheader("6. Export")
    st.download_button("Download LaTeX CV (.tex)", tex, "alastair_mcbride_cv.tex", "application/x-tex")
    with st.expander("View generated LaTeX"):
        st.code(tex, language="latex")

st.divider()
st.caption("Prototype uses transparent keyword matching, not an AI model or external ATS scorer. Review and compile the generated LaTeX in Overleaf before using it.")
