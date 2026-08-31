# Secure Project Management Dashboard with Smart Project Ranking and Feasibility Analysis

## 1. Project Description

This beginner-friendly Python application is an academic dashboard for managing multiple projects. It ranks projects using clear business rules and checks whether a project is feasible using available team, expertise, feature, time, and budget resources.

The project demonstrates resource management, priority-based decision making, project planning, risk evaluation, and basic password security. It is **not** an actual operating-system scheduler.

## 2. Features

- Basic login with SHA-256 password hashing
- Five ready-to-use sample projects
- Add and save new projects in a CSV file
- Transparent ranking score and High/Medium/Low priority levels
- Resource-based risk percentage
- SAFE or NOT OKAY feasibility result using the 40% rule
- Tables, metrics, progress bars, and simple charts
- Separate dashboard pages for home, ranking, feasibility, and combined results

## 3. Technologies Used

- Python 3
- Streamlit
- pandas
- CSV file storage

## 4. Project Structure

```text
project_management_dashboard/
├── app.py                 # Streamlit user interface
├── ranking.py             # Ranking formula and priority labels
├── feasibility.py         # Risk and feasibility calculations
├── security.py            # Password hashing and login check
├── data.py                # CSV loading and saving
├── requirements.txt       # Required Python packages
├── README.md              # Project documentation
└── data/
    └── projects.csv       # Sample and saved project data
```

## 5. Installation

Open the project folder in VS Code, then open its terminal and run:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt and run `.venv\Scripts\activate.bat`, or run the Streamlit command with the Python interpreter inside `.venv`.

## 6. Run in VS Code

```powershell
streamlit run app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`. Open that URL in a browser.

## 7. Sample Login Credentials

- Username: `admin`
- Password: `admin123`

The application compares a hash of the entered password with the stored hash. The plain password is not stored in the Python login module.

## 8. Ranking Formula

The ranking score is intentionally simple and explainable:

```text
Ranking Score =
  (Importance Score / 10) * 35
  + (Domain Relevance Score / 10) * 25
  + (Security Score / 10) * 20
  + ((10 - Complexity Score) / 10) * 10
  + (min(Number of Features, 10) / 10) * 10
```

Importance and domain relevance have the largest influence. Higher security scores are rewarded. Lower complexity is rewarded because it is easier to complete. Projects with a score of 70 or more are High Priority, 50 to 69.99 are Medium Priority, and scores below 50 are Low Priority.

## 9. Feasibility and Risk Calculation

The dashboard checks five possible shortfalls:

- Team size compared with required team size
- Available expertise compared with required expertise
- Available features compared with number of features
- Available time compared with required time
- Available budget compared with required budget

Each shortfall is converted to a percentage and the five percentages are averaged:

```text
Risk Percentage = average of the five resource shortfall percentages
```

A shortfall cannot create a negative risk value. The project rule is:

- Risk below 40% = SAFE
- Risk of 40% or higher = NOT OKAY

## 10. Example Output

The sample data creates different priorities and feasibility outcomes. For example, the Hospital Management System has high importance and security requirements but has resource gaps, so it demonstrates why a high-priority project can still be NOT OKAY. A project with enough team, time, budget, expertise, and capacity is shown as SAFE.

## 11. Operating Systems Connection

An operating system manages limited resources and decides which work should receive attention. This dashboard applies the same broad ideas to project management: it compares resource demands, uses priority-based decision making, and highlights resource shortages before work begins. It does not claim to schedule CPU processes, manage memory, or replace an operating system scheduler.

## 12. Possible Future Improvements

- Store users in a database with individually salted password hashes
- Add editing and deletion of projects
- Add project deadlines and dependency tracking
- Export ranked results to Excel or PDF
- Add role-based access for managers and team members
- Add automated tests and a database backend

## 13. Three-to-Five-Minute Demonstration

1. Start the app and log in with `admin` and `admin123`.
2. On Home, explain that the dashboard manages project priority and resource feasibility.
3. Open Project Ranking and point out the formula, sorted scores, priority labels, and chart.
4. Open Feasibility Analysis, select the Hospital Management System, and explain its resource gaps and NOT OKAY result.
5. Select a safer project and show the risk progress bar and SAFE result.
6. Open Add Project, save a small example project, then return to Project Results to show the combined ranking and feasibility view.

## Simple Presentation Explanation

- **data.py:** Reads projects from the CSV file and appends new projects.
- **security.py:** Hashes the password and checks the demonstration login.
- **ranking.py:** Applies weighted rules and assigns priority levels.
- **feasibility.py:** Measures resource shortfalls and calculates average risk.
- **app.py:** Connects the modules to the Streamlit pages and visual controls.

The exact terminal command to run the application is:

```powershell
streamlit run app.py
```
