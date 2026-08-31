"""Stitch-inspired Streamlit UI for the secure project dashboard."""

import streamlit as st

from data import load_projects, save_project
from feasibility import calculate_risk, get_feasibility_status, get_risk_reasons
from ranking import rank_projects
from security import check_login


st.set_page_config(page_title="Project Secure", page_icon="◈", layout="wide")
PRIMARY = "#3525cd"


def theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    :root{--primary:#3525cd;--surface:#eaf6ff;--muted:#464555;--outline:#b8cfe0}
    html,body,[class*="css"]{font-family:Inter,sans-serif}.stApp{background:var(--surface);color:#1b1b24}
    [data-testid="stSidebar"]{background:#d9efff;border-right:1px solid var(--outline)}
    [data-testid="stSidebar"]>div:first-child{padding:1.25rem 1rem}
    [data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] p,[data-testid="stSidebar"] span,[data-testid="stSidebar"] label{color:#1b1b24!important}
    [data-testid="stSidebar"] [role="radiogroup"] label{background:transparent;border-radius:999px;margin:2px 0;padding:8px 12px;transition:background .15s ease}
    [data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#e4e1ee}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input[aria-checked="true"]){background:#6063ee;color:#fff!important}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input[aria-checked="true"]) p,[data-testid="stSidebar"] [role="radiogroup"] label:has(input[aria-checked="true"]) span{color:#fff!important;font-weight:600}
    h1{font-size:2rem!important;font-weight:700!important;letter-spacing:-.02em}h2{font-weight:600!important}
    .subtitle{color:var(--muted);font-size:1rem;margin-top:-.7rem;margin-bottom:1.5rem}
    .card{background:#fff;border:1px solid var(--outline);border-radius:12px;padding:1.1rem;box-shadow:0 4px 6px -1px #0000000d,0 2px 4px -2px #0000000d;margin-bottom:1rem}
    .metric-card{min-height:120px}.metric-label,.eyebrow{color:var(--muted);font-size:.75rem;font-weight:600;letter-spacing:.05em;text-transform:uppercase}
    .metric-value{font-size:2rem;font-weight:700;margin-top:.45rem}.metric-icon{float:right;background:#eae6f4;border-radius:50%;color:var(--primary);font-size:1.25rem;padding:.55rem}
    .badge{border-radius:999px;display:inline-block;font-size:.72rem;font-weight:700;padding:.28rem .65rem}.badge-high{background:#ffdad6;color:#93000a}.badge-medium{background:#ffe8b5;color:#854d0e}.badge-low{background:#e4e1ee;color:#464555}.badge-safe{background:#d1fae5;color:#047857}.badge-risk{background:#ffdad6;color:#ba1a1a}
    .score{color:var(--primary);font-size:1.5rem;font-weight:700}.muted{color:var(--muted);font-size:.875rem}.risk-card{background:#ffdad6;border:1px solid #f4aaa3;border-radius:12px;padding:1.5rem;text-align:center}.safe-card{background:#d1fae5;border:1px solid #9de3c1;border-radius:12px;padding:1.5rem;text-align:center}.risk-number,.safe-number{font-size:4rem;font-weight:700;line-height:1.2}.risk-number{color:#ba1a1a}.safe-number{color:#047857}
    .stButton>button,.stFormSubmitButton>button{border-radius:8px;min-height:44px;font-weight:600}.stFormSubmitButton>button{background:var(--primary);color:white;border:0}
    @media(max-width:700px){h1{font-size:1.6rem!important}.metric-value{font-size:1.6rem}.risk-number,.safe-number{font-size:3rem}}
    </style>""", unsafe_allow_html=True)


def header(title, subtitle):
    st.title(title)
    st.markdown(f'<div class="subtitle">{subtitle}</div>', unsafe_allow_html=True)


def badge(value):
    kind = "safe" if value == "SAFE" else "risk" if value == "NOT OKAY" else value.split()[0].lower()
    return f'<span class="badge badge-{kind}">{value.upper()}</span>'


def login():
    st.markdown("<br><br>", unsafe_allow_html=True)
    _, center, _ = st.columns([1, 1.2, 1])
    with center:
        st.markdown('<div class="card" style="border-top:8px solid #3525cd;text-align:center"><h1>Secure Project Management</h1><p class="muted">Manage, rank and analyze your projects easily.</p></div>', unsafe_allow_html=True)
        with st.form("login_form"):
            username = st.text_input("Username", value="admin")
            password = st.text_input("Password", value="admin123", type="password")
            submitted = st.form_submit_button("Log In", width="stretch")
        if submitted:
            if check_login(username, password):
                st.session_state.logged_in = True
                st.rerun()
            st.error("Invalid username or password.")
        st.caption("◈ Secure Login • Demo credentials are in README.md")


def navigation():
    with st.sidebar:
        st.markdown("<div style='font-size:1.45rem;color:#4f46e5;font-weight:700'>SR_sreenadh</div>", unsafe_allow_html=True)
        st.markdown("### Project Secure")
        st.caption("Admin Panel • Project Management")
        st.divider()
        page = st.radio("Navigation", ["Dashboard", "Projects", "Smart Project Ranking", "Feasibility Analysis", "Add Project", "Project Details", "Results", "Settings"], label_visibility="collapsed")
        st.divider(); st.caption("Resource planning • v1.0.2")
        if st.button("Log out", width="stretch"):
            st.session_state.logged_in = False; st.rerun()
    return page


def risk_series(projects):
    return projects.set_index("Project Name").apply(calculate_risk, axis=1)


def dashboard(projects):
    header("Project Management Dashboard", "Monitor projects, priorities and feasibility in one place.")
    ranked = rank_projects(projects); risks = risk_series(projects)
    values = [("Total Projects", len(projects), "▣"), ("High Priority", (ranked["Priority Level"] == "High Priority").sum(), "!"), ("Safe Projects", (risks < 40).sum(), "✓"), ("High Risk", (risks >= 40).sum(), "△")]
    for column, (label, value, icon) in zip(st.columns(4), values):
        with column: st.markdown(f'<div class="card metric-card"><span class="metric-icon">{icon}</span><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>', unsafe_allow_html=True)
    chart, recent = st.columns([1.1, 1.4])
    with chart:
        st.markdown('<div class="card"><h3>Priority Overview</h3>', unsafe_allow_html=True)
        view = ranked[["Project Name", "Ranking Score"]].copy(); view["Project"] = view["Project Name"].str[:8]
        st.bar_chart(view.set_index("Project")["Ranking Score"], height=300, color=PRIMARY); st.markdown('</div>', unsafe_allow_html=True)
    with recent:
        st.markdown('<div class="card"><h3>Recent Projects</h3>', unsafe_allow_html=True)
        view = ranked[["Project Name", "Priority Level", "Ranking Score"]].copy(); view["Risk %"] = view["Project Name"].map(risks); view["Status"] = view["Risk %"].apply(get_feasibility_status)
        st.dataframe(view.rename(columns={"Project Name":"Project"}), hide_index=True, width="stretch"); st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h3>Systems Integration</h3><p class="muted">This dashboard demonstrates <b>resource management</b>, <b>priority-based decision making</b>, project planning, and basic security principles aligned with operating system concepts. It is not an actual OS scheduler.</p></div>', unsafe_allow_html=True)


def projects_page(projects):
    header("All Projects", "View and manage all registered projects.")
    search = st.text_input("Search projects", placeholder="Search projects by name, ID, or team...")
    priority = st.selectbox("Priority", ["All", "High Priority", "Medium Priority", "Low Priority"]); status = st.selectbox("Status", ["All", "SAFE", "NOT OKAY"])
    if st.button("＋ New Project", type="primary"): st.session_state.page_jump = "Add Project"; st.rerun()
    ranked = rank_projects(projects); risks = risk_series(projects); ranked["Risk %"] = ranked["Project Name"].map(risks); ranked["Status"] = ranked["Risk %"].apply(get_feasibility_status)
    if search: ranked = ranked[ranked["Project Name"].str.contains(search, case=False, na=False)]
    if priority != "All": ranked = ranked[ranked["Priority Level"] == priority]
    if status != "All": ranked = ranked[ranked["Status"] == status]
    for _, project in ranked.iterrows():
        st.markdown(f'<div class="card">{badge(project["Priority Level"])}<h3>{project["Project Name"]}</h3><p class="muted">Project evaluation and resource planning</p><hr><p><b>Importance:</b> {project["Importance Score"]}/10 &nbsp; <b>Complexity:</b> {project["Complexity Score"]}/10</p><p><b>Security:</b> Level {project["Security Score"]} &nbsp; <b>Team:</b> {project["Team Size"]} members</p><p>{badge(project["Status"])} <span class="score">{project["Ranking Score"]:.1f}</span> ranking score</p></div>', unsafe_allow_html=True)
        if st.button(f"View Details: {project['Project Name']}", key=f"details_{project['Project Name']}"): st.session_state.selected_project = project["Project Name"]; st.session_state.page_jump = "Project Details"; st.rerun()


def ranking_page(projects):
    header("Smart Project Ranking", "Projects are ranked using importance, complexity, security and domain relevance.")
    info, list_column = st.columns([1, 1.5])
    with info: st.markdown('<div class="card"><h3>ⓘ How Ranking Works</h3><p><b>★ Importance</b><br><span class="muted">Strategic value and ROI.</span></p><hr><p><b>▦ Domain Relevance</b><br><span class="muted">Alignment with the project domain.</span></p><hr><p><b>♧ Complexity</b><br><span class="muted">Lower complexity receives a better score.</span></p><hr><p><b>⬟ Security</b><br><span class="muted">Risk mitigation and data protection.</span></p></div>', unsafe_allow_html=True)
    ranked = rank_projects(projects)
    with list_column:
        st.markdown('<div class="card"><h3>Top 5 Projects</h3>', unsafe_allow_html=True)
        for number, (_, project) in enumerate(ranked.head(5).iterrows(), 1): st.markdown(f'<p><b style="color:{PRIMARY};font-size:1.3rem">{number}</b> &nbsp; <b>{project["Project Name"]}</b> &nbsp; {badge(project["Priority Level"])}<br><span class="muted">Score: {project["Ranking Score"]:.1f}/100</span></p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h3>Score Distribution Overview</h3>', unsafe_allow_html=True); st.bar_chart(ranked.set_index("Project Name")["Ranking Score"], height=320, color=PRIMARY); st.markdown('</div>', unsafe_allow_html=True)


def feasibility_page(projects):
    header("Project Feasibility Analysis", "Check project resources and calculate project risk.")
    name = st.selectbox("Select Project", projects["Project Name"].tolist(), key="feasibility_project"); project = projects[projects["Project Name"] == name].iloc[0]; risk = calculate_risk(project); status = get_feasibility_status(risk)
    details, risk_column = st.columns(2)
    with details:
        st.markdown('<div class="card"><h3 style="color:#3525cd">ⓘ PROJECT INFORMATION</h3>', unsafe_allow_html=True)
        for label, value in [("Team Size (Actual vs Required)", f'{project["Team Size"]} / {project["Required Team Size"]}'), ("Expertise", f'{project["Available Expertise"]} / {project["Required Expertise"]}'), ("Features", f'{project["Available Features"]} / {project["Number of Features"]}'), ("Time", f'{project["Available Time"]} / {project["Required Time"]} weeks'), ("Budget", f'${project["Available Budget"]:,.0f} / ${project["Required Budget"]:,.0f}')]: st.markdown(f'<p><span class="muted">{label}</span><br><b>{value}</b></p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with risk_column:
        css = "safe-card" if status == "SAFE" else "risk-card"; number = "safe-number" if status == "SAFE" else "risk-number"; title = "Project Feasible" if status == "SAFE" else "High Risk Detected"
        st.markdown(f'<div class="{css}">{badge(status)}<div class="{number}">{risk:.0f}%</div><h2>{title}</h2><p>Resources meet requirements.</p></div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h3 style="color:#3525cd">⌁ RISK FACTORS</h3>', unsafe_allow_html=True)
    for label, available, required in [("Team", "Team Size", "Required Team Size"), ("Expertise", "Available Expertise", "Required Expertise"), ("Features", "Available Features", "Number of Features"), ("Time", "Available Time", "Required Time"), ("Budget", "Available Budget", "Required Budget")]:
        gap = min(max((project[required] - project[available]) / max(project[required], 1), 0), 1); st.write(f"{label} • {gap * 100:.0f}% risk"); st.progress(gap)
    st.markdown('</div>', unsafe_allow_html=True); st.subheader("Main factors")
    for reason in get_risk_reasons(project): st.write(f"• {reason.capitalize()}")


def add_page():
    header("Add New Project", "Configure parameters for a new secure project evaluation.")
    with st.form("project_form"):
        st.markdown('<div class="card"><h3>Basic Information</h3>', unsafe_allow_html=True); name = st.text_input("Project Name", placeholder="e.g. Project Alpha"); st.text_area("Description", placeholder="Brief project overview..."); st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>Evaluation Scores</h3>', unsafe_allow_html=True); columns = st.columns(4); importance = columns[0].slider("Importance", 1, 10, 5); complexity = columns[1].slider("Complexity", 1, 10, 5); security = columns[2].slider("Security Requirement", 1, 10, 8); relevance = columns[3].slider("Domain Relevance", 1, 10, 6); st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>Metrics & Requirements</h3>', unsafe_allow_html=True); row = st.columns(4); team = row[0].number_input("Current Team Size", 1, 100, 4); required_team = row[1].number_input("Req. Team Size", 1, 100, 4); expertise = row[2].number_input("Current Expertise Level", 1, 10, 6); required_expertise = row[3].number_input("Req. Expertise Level", 1, 10, 6); row = st.columns(4); available_time = row[0].number_input("Estimated Time (weeks)", 1, 200, 12); required_time = row[1].number_input("Deadline Time (weeks)", 1, 200, 10); available_budget = row[2].number_input("Est. Budget ($)", 0, 1000000, 15000, step=1000); required_budget = row[3].number_input("Max Budget ($)", 0, 1000000, 15000, step=1000); features = st.number_input("Number of Key Features", 1, 100, 8); capacity = st.number_input("Available Feature Capacity", 1, 100, 8); st.markdown('</div>', unsafe_allow_html=True); submitted = st.form_submit_button("▣  Save Project", use_container_width=True)
    if submitted:
        if not name.strip(): st.error("Project Name is required."); return
        save_project({"Project Name": name.strip(), "Importance Score": importance, "Complexity Score": complexity, "Security Score": security, "Domain Relevance Score": relevance, "Team Size": team, "Required Expertise": required_expertise, "Number of Features": features, "Required Team Size": required_team, "Available Expertise": expertise, "Available Features": capacity, "Available Time": available_time, "Required Time": required_time, "Available Budget": available_budget, "Required Budget": required_budget}); st.success("Project added successfully.")


def details_page(projects):
    names = projects["Project Name"].tolist(); default = st.session_state.get("selected_project", names[0]); selected = st.selectbox("Select Project", names, index=names.index(default) if default in names else 0, key="details_project"); project = projects[projects["Project Name"] == selected].iloc[0]; row = rank_projects(projects).query("`Project Name` == @selected").iloc[0]; risk = calculate_risk(project); status = get_feasibility_status(risk)
    header(selected, "Project Details"); st.markdown(f'{badge(status)} &nbsp; {badge(row["Priority Level"])}', unsafe_allow_html=True); st.markdown(f'<div class="card"><h3>Project Information</h3><p><span class="eyebrow">Importance</span><br>{project["Importance Score"]}/10</p><p><span class="eyebrow">Complexity</span><br>{project["Complexity Score"]}/10</p><p><span class="eyebrow">Security Requirement</span><br>Level {project["Security Score"]}</p><p><span class="eyebrow">Domain Relevance</span><br>{project["Domain Relevance Score"]}/10</p></div>', unsafe_allow_html=True)
    a, b = st.columns(2); a.metric("Ranking Score", f'{row["Ranking Score"]:.1f} / 100'); b.metric("Risk Level", f"{risk:.1f}%")
    st.markdown('<div class="card"><h3>Feasibility & Risk Details</h3>', unsafe_allow_html=True); [st.info(reason.capitalize()) for reason in get_risk_reasons(project)]; st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h3>Team & Resources</h3>', unsafe_allow_html=True); st.write(f'Required team: **{project["Required Team Size"]}** | Available: **{project["Team Size"]}**'); st.progress(min(project["Team Size"] / max(project["Required Team Size"], 1), 1.0)); st.write(f'Expertise coverage: **{project["Available Expertise"]} / {project["Required Expertise"]}**'); st.progress(min(project["Available Expertise"] / max(project["Required Expertise"], 1), 1.0)); st.markdown('</div>', unsafe_allow_html=True)


def results_page(projects):
    header("Project Analysis Results", "Comprehensive breakdown of feasibility, risk, and ranking."); ranked = rank_projects(projects); ranked["Risk %"] = ranked["Project Name"].map(risk_series(projects)); ranked["Feasibility"] = ranked["Risk %"].apply(get_feasibility_status); top = ranked.iloc[0]
    st.markdown(f'<div class="card"><h3>🏆 Top Recommended</h3><div class="eyebrow">Project Name</div><h2 style="color:{PRIMARY}">{top["Project Name"]}</h2>{badge(top["Feasibility"])} &nbsp; <span class="badge badge-low">RANK #1</span></div>', unsafe_allow_html=True); st.markdown('<div class="card"><h3>Detailed Matrix</h3>', unsafe_allow_html=True); st.dataframe(ranked[["Project Name", "Ranking Score", "Priority Level", "Risk %", "Feasibility"]].rename(columns={"Project Name":"Project", "Priority Level":"Priority"}), hide_index=True, use_container_width=True); st.markdown('</div>', unsafe_allow_html=True); st.line_chart(ranked.set_index("Project Name")[["Ranking Score", "Risk %"]], color=[PRIMARY, "#ba1a1a"])


def settings_page():
    header("Settings", "Manage your profile, security, and dashboard preferences.")
    st.markdown('<div class="card"><h2 style="color:#3525cd">Profile</h2>', unsafe_allow_html=True); st.text_input("Username", value="admin", disabled=True); st.text_input("Role", value="System Administrator", disabled=True); st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h2 style="color:#3525cd">Security</h2>', unsafe_allow_html=True); st.button("▣  Change Password", use_container_width=True); st.button("⬟  Login Security (2FA)", use_container_width=True); st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h2 style="color:#3525cd">Dashboard</h2>', unsafe_allow_html=True); st.selectbox("Default Project View", ["List View", "Board View", "Analytics"]); st.toggle("Notification Settings", value=True); st.markdown('</div>', unsafe_allow_html=True)


def main():
    theme()
    if not st.session_state.get("logged_in", False): login(); return
    projects = load_projects(); page = st.session_state.pop("page_jump", None) or navigation()
    functions = {"Dashboard": dashboard, "Projects": projects_page, "Smart Project Ranking": ranking_page, "Feasibility Analysis": feasibility_page, "Add Project": lambda _: add_page(), "Project Details": details_page, "Results": results_page, "Settings": lambda _: settings_page()}
    functions[page](projects)


if __name__ == "__main__": main()