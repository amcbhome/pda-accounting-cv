
import re
import streamlit as st

st.set_page_config(
    page_title="Accounting CV Builder",
    page_icon="📄",
    layout="wide"
)

# --------------------------------------------------
# PERMANENT PDA QUALIFICATION REFERENCE
# --------------------------------------------------

PDA_UNITS = [
    {
        "name": "Recording Financial Information (F7JV 34) OR Recording Financial Transactions (F847 33)",
        "evidence": (
            "The PDA covers recording financial information or transactions. "
            "The leaflet describes double-entry bookkeeping, extracting a trial "
            "balance and preparing a VAT return."
        ),
        "terms": [
            "double-entry", "double entry", "bookkeeping",
            "book-keeping", "trial balance", "vat return",
            "financial transactions"
        ]
    },
    {
        "name": "Using Financial Accounting Software (F7JP 34)",
        "evidence": (
            "Develops knowledge and skills in using financial accounting "
            "software and preparing and producing accounting reports."
        ),
        "terms": [
            "accounting software", "financial accounting software",
            "accounting reports", "accounting system"
        ]
    },
    {
        "name": "Payroll (H4J9 34)",
        "evidence": (
            "Covers basic payroll calculations and procedures, including "
            "using a payroll software package to process payroll."
        ),
        "terms": [
            "payroll", "payroll calculations", "payroll procedures"
        ]
    }
]

# Keyword matching identifies requirements for review.
# It does not establish professional experience.

MATCH_TERMS = {
    "Bank reconciliation": [
        "bank reconciliation", "bank reconciliations"
    ],
    "Purchase ledger / accounts payable": [
        "purchase ledger", "accounts payable"
    ],
    "Sales ledger / accounts receivable": [
        "sales ledger", "accounts receivable"
    ],
    "Invoice processing": [
        "invoice processing", "supplier invoices"
    ],
    "Credit control": [
        "credit control", "credit controller"
    ],
    "Month-end / period-end": [
        "month-end", "month end", "period-end", "period end"
    ],
    "Excel": ["excel", "spreadsheets"],
    "Sage": ["sage"],
    "Xero": ["xero"],
    "QuickBooks": ["quickbooks"],
    "Financial reporting": [
        "financial reporting", "financial statements"
    ],
    "Management accounting": [
        "management accounting", "cost accounting"
    ],
    "Budgeting / forecasting": [
        "budgeting", "forecasting", "budgets"
    ],
    "Taxation": [
        "taxation", "tax compliance", "tax calculations"
    ],
    "Audit": ["audit", "auditing"],
    "Data analysis": [
        "data analysis", "data analytics"
    ],
    "Python": ["python"],
    "SQL": ["sql"],
    "Accounts payable": [
        "accounts payable", "payables"
    ]
}


# --------------------------------------------------
# LATEX FUNCTIONS
# --------------------------------------------------

def tex_escape(value):
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}"
    }

    return "".join(
        replacements.get(char, char)
        for char in str(value or "")
    )


def latex_list(items):
    clean = [
        item.strip()
        for item in items
        if item and item.strip()
    ]

    if not clean:
        return ""

    return (
        "\\begin{itemize}\n"
        + "\n".join(
            "\\item " + tex_escape(item)
            for item in clean
        )
        + "\n\\end{itemize}\n"
    )


def make_tex(data):

    sections = []

    def add_section(title, body):
        if body.strip():
            sections.append(
                r"\section*{" + title + "}\n" + body
            )

    # PROFILE
    add_section(
        "Professional Profile",
        tex_escape(data["profile"])
    )

    # SKILLS
    skill_groups = []

    for heading, items in data["skill_groups"]:

        values = [
            item.strip()
            for item in items.splitlines()
            if item.strip()
        ]

        if values:
            skill_groups.append(
                r"\textbf{" + tex_escape(heading) + r"}\\ "
                + ", ".join(tex_escape(x) for x in values)
            )

    add_section("Skills", "\n\n".join(skill_groups))

    # EDUCATION
    education = (
        r"\textbf{BAcc (Hons) Accounting} \hfill "
        + tex_escape(data["education_dates"])
        + r"\\ "
        + tex_escape(data["university"])
        + r"\\ "
        + tex_escape(data["education_detail"])
    )

    add_section("Education", education)

    # EMPLOYMENT
    experience_blocks = []

    for job in data["jobs"]:

        title = job["title"].strip()
        employer = job["employer"].strip()
        dates = job["dates"].strip()
        location = job["location"].strip()

        bullets = [
            item.strip()
            for item in job["duties"].splitlines()
            if item.strip()
        ]

        if employer or title or bullets:

            heading = (
                r"\textbf{"
                + tex_escape(employer)
                + " -- "
                + tex_escape(title)
                + "}"
            )

            if dates:
                heading += (
                    r" \hfill " + tex_escape(dates)
                )

            if location:
                heading += (
                    r"\\ " + tex_escape(location)
                )

            experience_blocks.append(
                heading + "\n" + latex_list(bullets)
            )

    add_section(
        "Employment Experience",
        "\n".join(experience_blocks)
    )

    # PROJECTS
    project_blocks = []

    for project in data["projects"]:

        if project["name"].strip() or project["detail"].strip():

            project_blocks.append(
                r"\textbf{"
                + tex_escape(project["name"])
                + "}\\\n"
                + tex_escape(project["detail"])
            )

    add_section(
        "Practical Projects",
        "\n\n".join(project_blocks)
    )

    # PDA QUALIFICATION
    qualification = (
        r"\textbf{SQA Professional Development Award (PDA) in Book-keeping}\\ "
        r"Group Award G8XN 47 \quad "
        r"SCQF Level 7 \quad "
        r"24 SCQF credit points\\ "
        r"Three mandatory units: Recording Financial Information "
        r"or Recording Financial Transactions; "
        r"Using Financial Accounting Software; Payroll."
    )

    add_section(
        "Professional Qualification",
        qualification
    )

    # TRAINING
    add_section(
        "Additional Training",
        tex_escape(data["training"])
    )

    # HEADER
    header = (
        r"\begin{center}" + "\n"
        + r"{\LARGE\bfseries "
        + tex_escape(data["name"])
        + r"}\\[3pt]" + "\n"
        + r"{\small "
        + tex_escape(data["headline"])
        + r"}\\[4pt]" + "\n"
        + tex_escape(data["location"])
        + r" \quad "
        + tex_escape(data["phone"])
        + r" \quad "
        + r"\href{mailto:"
        + tex_escape(data["email"])
        + "}{"
        + tex_escape(data["email"])
        + r"}\\ " + "\n"
        + r"\href{"
        + tex_escape(data["linkedin"])
        + r"}{LinkedIn}"
        + r"\end{center}" + "\n"
    )

    document = r"""
\documentclass[10pt,a4paper]{article}
\usepackage[margin=1.55cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{xcolor}
\usepackage{titlesec}

\definecolor{navy}{HTML}{17365D}

\titleformat{\section}
{\large\bfseries\color{navy}}
{}{0em}{}[\titlerule]

\setlist[itemize]{leftmargin=*,nosep,topsep=2pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\pagestyle{empty}

\begin{document}
"""

    document += header
    document += "\n\n".join(sections)
    document += "\n\\end{document}\n"

    return document


# --------------------------------------------------
# STREAMLIT INTERFACE
# --------------------------------------------------

st.title("Accounting CV Builder")

st.caption(
    "A permanent candidate evidence library matched to each vacancy. "
    "Advert keywords are prompts for review, not automatic claims."
)


# CANDIDATE DETAILS

with st.sidebar:

    st.header("Candidate details")

    name = st.text_input(
        "Name",
        "Alastair McBride"
    )

    headline = st.text_input(
        "CV headline",
        "ACCOUNTING | BOOKKEEPING | FINANCIAL ANALYSIS"
    )

    location = st.text_input(
        "Location",
        "Hawick, Scottish Borders"
    )

    phone = st.text_input(
        "Phone",
        "07995 780953"
    )

    email = st.text_input(
        "Email",
        "amcb.home@gmail.com"
    )

    linkedin = st.text_input(
        "LinkedIn URL",
        "https://www.linkedin.com/in/alastairmcbride"
    )

    st.divider()

    st.caption(
        "Check all contact details and employment dates before exporting."
    )


# --------------------------------------------------
# VACANCY
# --------------------------------------------------

st.subheader("1. Vacancy")

advert = st.text_area(
    "Paste the complete job advert",
    height=220,
    placeholder=(
        "Include responsibilities, essential criteria "
        "and desirable criteria."
    )
)


# --------------------------------------------------
# PROFESSIONAL PROFILE
# --------------------------------------------------

st.subheader("2. Professional profile")

profile = st.text_area(
    "Tailor this profile to the vacancy",
    (
        "Accounting graduate with a BAcc (Hons) in Accounting "
        "and an SQA Professional Development Award in Book-keeping "
        "(SCQF Level 7). Combines academic grounding in financial "
        "reporting, management accounting, taxation and audit with "
        "operational experience requiring accuracy, systematic "
        "checking and adherence to procedures. Develops Python "
        "and Streamlit applications for data analysis and "
        "decision support."
    ),
    height=105
)


# --------------------------------------------------
# SKILLS
# --------------------------------------------------

st.subheader("3. Skills library")

col1, col2, col3 = st.columns(3)

with col1:

    finance_skills = st.text_area(
        "Accounting knowledge",
        (
            "Double-entry bookkeeping\n"
            "Trial balance\n"
            "VAT principles\n"
            "Financial reporting\n"
            "Management accounting\n"
            "Taxation\n"
            "Audit principles"
        ),
        height=145
    )

with col2:

    analytical_skills = st.text_area(
        "Data and analytical skills",
        (
            "Data analysis\n"
            "Data modelling\n"
            "Forecasting\n"
            "Linear programming\n"
            "Inventory analysis\n"
            "Variance analysis"
        ),
        height=145
    )

with col3:

    software_skills = st.text_area(
        "Software and systems",
        (
            "Excel\n"
            "Python\n"
            "SQL\n"
            "Streamlit\n"
            "Xero\n"
            "Sage\n"
            "QuickBooks\n"
            "GitHub"
        ),
        height=145
    )


# --------------------------------------------------
# EDUCATION
# --------------------------------------------------

st.subheader("4. Education and qualification")

education_dates = st.text_input(
    "Degree dates",
    "2021–2025"
)

university = st.text_input(
    "University",
    "University of the West of Scotland, Paisley"
)

education_detail = st.text_area(
    "Relevant study",
    (
        "Financial reporting, management accounting, taxation, "
        "audit principles, accounting information systems and "
        "data analysis. Dissertation: AI integration in accounting "
        "workflows using Python analytics and automation."
    ),
    height=75
)

training = st.text_input(
    "Additional training and certification",
    "Xero Advisor Certification; training in Sage, Xero and QuickBooks."
)


# --------------------------------------------------
# EMPLOYMENT HISTORY
# --------------------------------------------------

st.subheader("5. Employment history")

st.caption(
    "These entries are drawn from your previous CV. "
    "Verify dates, locations and wording."
)

job_defaults = [
    (
        "Concept Resources",
        "Facilities Operative",
        "2026–Present",
        "Galashiels",
        (
            "Deliver cleaning and facilities services at a banking site, "
            "maintaining hygiene and operational standards.\n"
            "Manage scheduled duties independently and follow "
            "established procedures."
        )
    ),
    (
        "Retail & Asset Solutions (RAS)",
        "Stock Counter",
        "2026",
        "Kilmarnock",
        (
            "Use handheld scanning equipment to check and verify stock "
            "levels in store and back-office environments.\n"
            "Record stock information accurately and carry out "
            "systematic checks."
        )
    ),
    (
        "Isola UK Ltd",
        "Technical Assistant – Quality Control",
        "1986–1991",
        "Cumbernauld",
        (
            "Conduct quality control operations for a manufacturer "
            "of bare printed circuit board panels.\n"
            "Evaluate and authorise material dispatch, communicating "
            "with management to maintain customer standards."
        )
    )
]

jobs = []

for i, defaults in enumerate(job_defaults):

    with st.expander(
        f"Employment entry {i + 1}: {defaults[0]}",
        expanded=(i == 0)
    ):

        employer = st.text_input(
            "Employer",
            defaults[0],
            key=f"emp{i}"
        )

        title = st.text_input(
            "Job title",
            defaults[1],
            key=f"title{i}"
        )

        dates = st.text_input(
            "Dates",
            defaults[2],
            key=f"dates{i}"
        )

        loc = st.text_input(
            "Location",
            defaults[3],
            key=f"loc{i}"
        )

        duties = st.text_area(
            "Duties and evidence (one bullet per line)",
            defaults[4],
            height=95,
            key=f"duties{i}"
        )

        jobs.append({
            "employer": employer,
            "title": title,
            "dates": dates,
            "location": loc,
            "duties": duties
        })


# --------------------------------------------------
# PRACTICAL PROJECTS
# --------------------------------------------------

st.subheader("6. Practical projects")

project_defaults = [
    (
        "Logistics Optimisation – Python, PuLP and Streamlit",
        (
            "Built an interactive decision-support application using "
            "linear programming to evaluate delivery allocation, "
            "depot supply, store capacity and transport costs."
        )
    ),
    (
        "Accounting and Data Analytics Applications",
        (
            "Developed Python-based applications and analytical "
            "workflows to explore accounting processes, data analysis "
            "and decision support."
        )
    )
]

projects = []

for i, (project_name, project_detail) in enumerate(project_defaults):

    with st.expander(
        project_name,
        expanded=(i == 0)
    ):

        project_name = st.text_input(
            "Project title",
            project_name,
            key=f"pname{i}"
        )

        project_detail = st.text_area(
            "Project description",
            project_detail,
            height=75,
            key=f"pdetail{i}"
        )

        projects.append({
            "name": project_name,
            "detail": project_detail
        })


# --------------------------------------------------
# VACANCY MATCHING
# --------------------------------------------------

st.subheader("7. Match the advert to candidate evidence")

if st.button(
    "Analyse vacancy",
    type="primary",
    disabled=not advert.strip()
):

    advert_text = re.sub(
        r"\s+",
        " ",
        advert.lower()
    )

    matches = [
        (
            label,
            [
                term
                for term in terms
                if term in advert_text
            ]
        )
        for label, terms in MATCH_TERMS.items()
    ]

    matches = [
        (label, hits)
        for label, hits in matches
        if hits
    ]

    pda_matches = []

    for unit in PDA_UNITS:

        hits = [
            term
            for term in unit["terms"]
            if term in advert_text
        ]

        if hits:
            pda_matches.append((unit, hits))

    st.session_state["advert_matches"] = matches
    st.session_state["pda_matches"] = pda_matches


if "advert_matches" in st.session_state:

    st.markdown("**Recognised vacancy requirements**")

    if st.session_state["advert_matches"]:

        for label, hits in st.session_state["advert_matches"]:

            st.write(
                f"- **{label}** — advert wording: {', '.join(hits)}"
            )

    else:

        st.info(
            "No terms from the current matching dictionary were detected."
        )

    st.markdown("**PDA unit relevance**")

    if st.session_state["pda_matches"]:

        for unit, hits in st.session_state["pda_matches"]:

            with st.expander(unit["name"]):

                st.write(unit["evidence"])

                st.caption(
                    "Matched advert wording: " + ", ".join(hits)
                )

    else:

        st.write("No direct PDA unit wording detected.")

    st.warning(
        "A keyword match indicates relevance to review. "
        "It does not establish that you have performed the task professionally."
    )

    st.info(
        "Use the evidence sections above to decide what belongs in the CV. "
        "Do not add a skill solely because it appears in the advert."
    )


# --------------------------------------------------
# GENERATE LATEX CV
# --------------------------------------------------

st.subheader("8. Generate LaTeX CV")

st.caption(
    "Review every claim and date before exporting."
)

if st.button("Build LaTeX CV"):

    data = {
        "name": name,
        "headline": headline,
        "location": location,
        "phone": phone,
        "email": email,
        "linkedin": linkedin,
        "profile": profile,
        "skill_groups": [
            ("Accounting knowledge", finance_skills),
            ("Data and analytical skills", analytical_skills),
            ("Software and systems", software_skills)
        ],
        "education_dates": education_dates,
        "university": university,
        "education_detail": education_detail,
        "jobs": jobs,
        "projects": projects,
        "training": training
    }

    tex = make_tex(data)

    st.session_state["generated_tex"] = tex


if "generated_tex" in st.session_state:

    st.download_button(
        "Download LaTeX CV (.tex)",
        st.session_state["generated_tex"],
        "alastair_mcbride_cv.tex",
        "application/x-tex"
    )

    with st.expander("Preview LaTeX source"):

        st.code(
            st.session_state["generated_tex"],
            language="latex"
        )


st.divider()

st.caption(
    "This version uses transparent keyword matching only. "
    "It does not generate an ATS score or independently verify "
    "candidate claims. Compile in Overleaf and check page length "
    "and formatting before submitting."
)
