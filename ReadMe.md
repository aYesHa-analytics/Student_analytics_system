#  TEYZIX CORE - Student Analytics System

A Python-based student analytics platform developed as part of the **TEYZIX CORE Internship Program**. The system manages academic records, performs performance analysis, generates automated reports, visualizes trends, and provides an interactive dashboard using Streamlit.

---

## Objective

Educational institutions often struggle to monitor student performance, identify weak students, and analyze subject-wise trends efficiently.

This project transforms raw academic data into meaningful insights through data analytics, reporting, and visualization.

---

##  Features

### 📋 Student Management (CRUD)

* Add new student records
* Update existing student information and marks
* Delete student records
* View all students in tabular format

###  Performance Calculation

* Calculate total marks
* Calculate average marks
* Calculate percentage scores
* Assign grades automatically (A–F)

### Analytics Dashboard

* Identify top-performing students
* Detect weak students (below 60%)
* Generate subject-wise average marks
* Compare class-wise performance
* Rule-based performance prediction (Excellent, Good, Average, At Risk)

### Reporting System

* Generate complete performance reports
* Export class-wise reports
* Store reports automatically in text format
* Organize reports inside the `reports/` directory

###  Data Visualization

* Subject-wise average marks chart
* Class-wise performance comparison chart
* Save visualizations automatically as PNG files

###  Streamlit Dashboard

* Interactive web-based dashboard
* Real-time student analytics
* Dynamic charts and insights
* User-friendly interface

###  Data Persistence

* CSV-based storage system
* Automatic saving of updates
* Persistent dataset management

###  Error Handling

* Input validation
* Duplicate Student ID checks
* Invalid marks handling
* File handling using try-except blocks

---

##  Technology Stack

* Python 3.x
* Pandas
* Matplotlib
* Streamlit
* CSV
---

## 📁 Project Structure

```text
Student-Analytics-System/
│
├── main.py                           # Main menu-driven application
├── student_analytics.py             # CRUD operations and analytics logic
├── visual.py                        # Data visualization module
├── dashboard.py                     # Streamlit dashboard
├── students.csv                     # Student dataset
├── requirements.txt                # Project dependencies
├── README.md
│
├── full_report.txt                  # Complete performance report
├── performance_visualization.png    # Generated charts
│
├── reports/
│   ├── Class_10_Report.txt
│   ├── Class_11_Report.txt
│   └── Class_12_Report.txt
│
└── screenshots/
    ├── menu.png
    ├── analytics.png
    ├── charts.png
    ├── reports.png
    └── dashboard.png
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/student-analytics-system.git
cd student-analytics-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install pandas matplotlib streamlit
```

---

## ▶️ How to Run

### Run the main application

```bash
python main.py
```

### Run visualizations

```bash
python visual.py
```

### Launch the Streamlit dashboard

```bash
streamlit run dashboard.py
```

---

## 🖥️ Main Menu Options

1. View All Students
2. Add New Student
3. Update Student Marks
4. Delete Student
5. Show Analytics Dashboard
6. Generate Full Report
7. Export Class-wise Reports
8. Save & Exit

---

##  Generated Outputs

* Updated dataset → `students.csv`
* Full summary report → `full_report.txt`
* Class-wise reports → `reports/`
* Charts → `performance_visualization.png`

---

##  System Workflow

```text
CSV Dataset
     ↓
Pandas DataFrame
     ↓
Data Validation
     ↓
CRUD Operations
     ↓
Performance Calculation
     ↓
Analytics & Prediction
     ↓
Reports & Visualizations
     ↓
Streamlit Dashboard
```

---

##  Sample Outputs

Add screenshots of:

* Main menu
* Student records
* Analytics dashboard
* Generated reports
* Visualizations
* Streamlit dashboard


---

## Posiible Future Enhancements

* Email report automation
* PDF report generation
* Machine learning-based performance prediction
* Database integration (MySQL/PostgreSQL)
* User authentication system

---

## Author

Developed as part of the **TEYZIX CORE Internship Program**.

---
