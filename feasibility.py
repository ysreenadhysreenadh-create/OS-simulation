"""Resource-based feasibility and risk calculations."""


def calculate_risk(project):
    """Calculate risk as the average of five resource shortfall percentages."""
    shortfalls = [
        max(0, project["Required Team Size"] - project["Team Size"])
        / max(project["Required Team Size"], 1),
        max(0, project["Required Expertise"] - project["Available Expertise"])
        / max(project["Required Expertise"], 1),
        max(0, project["Required Time"] - project["Available Time"])
        / max(project["Required Time"], 1),
        max(0, project["Required Budget"] - project["Available Budget"])
        / max(project["Required Budget"], 1),
        max(0, project["Number of Features"] - project["Available Features"])
        / max(project["Number of Features"], 1),
    ]
    return round(sum(shortfalls) / len(shortfalls) * 100, 2)


def get_feasibility_status(risk_percentage):
    """The project rule treats risk below 40% as safe."""
    return "SAFE" if risk_percentage < 40 else "NOT OKAY"


def get_risk_reasons(project):
    """Describe resource gaps that contribute to the project's risk."""
    reasons = []
    if project["Team Size"] < project["Required Team Size"]:
        reasons.append("team size is below the requirement")
    if project["Available Expertise"] < project["Required Expertise"]:
        reasons.append("available expertise is below the requirement")
    if project["Available Features"] < project["Number of Features"]:
        reasons.append("the feature workload is larger than the available capacity")
    if project["Available Time"] < project["Required Time"]:
        reasons.append("available time is below the required time")
    if project["Available Budget"] < project["Required Budget"]:
        reasons.append("available budget is below the required budget")
    return reasons or ["all listed resources meet the project requirements"]
