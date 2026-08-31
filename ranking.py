"""Simple, explainable project ranking calculations."""


def calculate_ranking_score(project):
    """Return a score from 0 to 100 using weighted project factors."""
    return round(
        project["Importance Score"] * 10 * 0.35
        + project["Domain Relevance Score"] * 10 * 0.25
        + project["Security Score"] * 10 * 0.20
        + (10 - project["Complexity Score"]) * 10 * 0.10
        + min(project["Number of Features"], 10) * 10 * 0.10,
        2,
    )


def get_priority_level(score):
    """Convert a ranking score into a simple priority label."""
    if score >= 70:
        return "High Priority"
    if score >= 50:
        return "Medium Priority"
    return "Low Priority"


def rank_projects(projects):
    """Add ranking columns and return projects from highest to lowest."""
    ranked_projects = projects.copy()
    ranked_projects["Ranking Score"] = ranked_projects.apply(
        calculate_ranking_score, axis=1
    )
    ranked_projects["Priority Level"] = ranked_projects["Ranking Score"].apply(
        get_priority_level
    )
    return ranked_projects.sort_values("Ranking Score", ascending=False).reset_index(
        drop=True
    )
