"""Data loading and saving helpers for the project dashboard."""

from pathlib import Path

import pandas as pd


PROJECT_FILE = Path(__file__).parent / "data" / "projects.csv"


def load_projects():
    """Load saved projects from the CSV file."""
    return pd.read_csv(PROJECT_FILE)


def save_project(project_details):
    """Append one project to the CSV file."""
    projects = load_projects()
    updated_projects = pd.concat(
        [projects, pd.DataFrame([project_details])], ignore_index=True
    )
    updated_projects.to_csv(PROJECT_FILE, index=False)
