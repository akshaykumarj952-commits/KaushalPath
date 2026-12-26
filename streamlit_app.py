"""KaushalPath on Streamlit. Uses the same roles, prompt and scoring as the FastAPI backend."""

import io
import os
import sys
from pathlib import Path
from xml.sax.saxutils import escape

import plotly.graph_objects as go
import streamlit as st
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

sys.path.insert(0, str(Path(__file__).parent / "backend"))

import claude_service  # noqa: E402
from skill_data import RESOURCES, ROLES, all_skill_names  # noqa: E402

# A public app spends the owner's API credits, so each visit gets a few analyses.
MAX_ANALYSES = 3
COLORS = {"strong": "#10b981", "basic": "#f59e0b", "missing": "#ef4444"}
ICONS = {"strong": "🟢 Strong", "basic": "🟡 Basic", "missing": "🔴 Missing"}

st.set_page_config(page_title="KaushalPath", page_icon="🧭", layout="wide")


def load_secrets() -> None:
    """Copy Streamlit secrets into the environment, where the analysis code reads them."""
    for name in ("ANTHROPIC_API_KEY", "CLAUDE_MODEL"):
        try:
            value = st.secrets.get(name)
        except FileNotFoundError:  # no secrets file when running locally
            return
        if value:
            os.environ[name] = str(value)


def sample_result() -> dict:
    """A fixed Data Engineer example so visitors can see the dashboard without an API call."""
    scores = [75, 70, 15, 0, 20, 35, 55, 40, 45, 10]
    rows = []
    for skill, score in zip(ROLES["data-engineer"]["skills"], scores):
        rows.append(
            {
                "skill": skill["name"],
                "current": score,
                "required": skill["required"],
                "status": claude_service._status(score, skill["required"]),
                "evidence": "Sample evidence.",
                "subskills": ["Core concepts", "A small hands-on project"],
            }
        )
    roadmap = [
        {
            "title": f"Learn {name}",
            "skill": name,
            "outcome": f"Build a small project that uses {name}.",
            "hours": 12,
            "resources": [RESOURCES[key]],
        }
        for name, key in (("Spark", "spark"), ("Kafka", "kafka"), ("Airflow", "airflow"))
    ]
    match = round(100 * sum(min(r["current"] / r["required"], 1) for r in rows) / len(rows))
    return {
        "sample": True,
        "role": "Data Engineer",
        "match_percent": match,
        "readiness_score": 52,
        "summary": "You have a good start in Python and SQL. Focus next on the pipeline tools this role needs.",
        "extracted_skills": ["Python", "SQL", "Git"],
        "skills": rows,
        "roadmap": roadmap,
        "total_hours": 36,
    }


def largest_gaps(result: dict) -> list[tuple[str, int]]:
    gaps = [(r["skill"], r["required"] - r["current"]) for r in result["skills"]]
    return sorted([g for g in gaps if g[1] > 0], key=lambda g: -g[1])[:3]


def radar(rows: list[dict]) -> go.Figure:
    names = [r["skill"] for r in rows]
    fig = go.Figure()
    for label, key, color in (("Required level", "required", "#94a3b8"), ("Your level", "current", "#8b5cf6")):
        values = [r[key] for r in rows]
        fig.add_trace(
            go.Scatterpolar(
                r=values + values[:1], theta=names + names[:1], name=label, fill="toself", line={"color": color}
            )
        )
    fig.update_layout(
        polar={"bgcolor": "rgba(0,0,0,0)", "radialaxis": {"range": [0, 100], "showticklabels": False}},
        legend={"orientation": "h"},
        margin={"l": 60, "r": 60, "t": 30, "b": 30},
        height=460,
    )
    return fig


def ring(percent: int) -> go.Figure:
    fig = go.Figure(
        go.Pie(
            values=[percent, 100 - percent],
            hole=0.75,
            sort=False,
            direction="clockwise",
            marker={"colors": ["#8b5cf6", "rgba(128,128,128,0.25)"]},
            textinfo="none",
            hoverinfo="skip",
        )
    )
    fig.update_layout(
        showlegend=False,
        height=230,
        margin={"l": 0, "r": 0, "t": 10, "b": 10},
        annotations=[{"text": f"<b>{percent}%</b>", "showarrow": False, "font": {"size": 34}}],
    )
    return fig


def status_bar(counts: dict[str, int]) -> go.Figure:
    fig = go.Figure()
    for status, count in counts.items():
        fig.add_trace(
            go.Bar(x=[count], y=[""], orientation="h", name=status.title(), marker={"color": COLORS[status]})
        )
    fig.update_layout(
        barmode="stack",
        height=60,
        showlegend=False,
        margin={"l": 0, "r": 0, "t": 0, "b": 0},
        xaxis={"visible": False},
        yaxis={"visible": False},
    )
    return fig


def build_pdf(result: dict) -> bytes:
    styles = getSampleStyleSheet()
    buffer = io.BytesIO()
    story = []

    def add(text: str, style: str = "BodyText") -> None:
        story.append(Paragraph(text, styles[style]))

    add(f"KaushalPath: your {escape(result['role'])} results", "Title")
    if result.get("sample"):
        add("Sample data, not a real Claude analysis.")
    add("Scores are AI estimates, not a formal assessment.")
    add(f"Skill match: {result['match_percent']}%. Readiness score: {result['readiness_score']} of 100.")
    add(escape(result["summary"]))
    add("Skill details", "Heading2")
    for row in result["skills"]:
        add(f"<b>{escape(row['skill'])}</b>: {row['status'].title()}, {row['current']} of {row['required']} required")
    add("Learning roadmap", "Heading2")
    for number, step in enumerate(result["roadmap"], 1):
        add(f"{number}. {escape(step['title'])} (about {step['hours']} hours)", "Heading3")
        add(escape(step["outcome"]))
        for resource in step["resources"]:
            url = escape(resource["url"])
            add(f'{escape(resource["title"])}: <a href="{url}" color="blue">{url}</a>')
        story.append(Spacer(1, 6))
    SimpleDocTemplate(buffer, title="KaushalPath results").build(story)
    return buffer.getvalue()


def show_results(result: dict) -> None:
    st.header(f"Your {result['role']} results")
    if result.get("sample"):
        st.warning("Sample data, not a real Claude analysis.")
    st.caption("Scores are AI estimates, not a formal assessment.")

    counts = {s: sum(r["status"] == s for r in result["skills"]) for s in COLORS}
    left, middle, right = st.columns(3)
    with left.container(border=True):
        st.markdown("**Skill match**")
        st.plotly_chart(ring(result["match_percent"]), config={"displayModeBar": False})
        st.markdown(f"Readiness score: **{result['readiness_score']}** of 100")
    with middle.container(border=True):
        st.markdown("**Skill status**")
        st.plotly_chart(status_bar(counts), config={"displayModeBar": False})
        for status, count in counts.items():
            st.markdown(f"{ICONS[status]}: **{count}**")
        st.markdown(f"Learning roadmap: about {result['total_hours']} hours")
    with right.container(border=True):
        st.markdown("**Largest skill gaps**")
        gaps = largest_gaps(result)
        for name, points in gaps:
            st.progress(min(points, 100) / 100, text=f"{name}: {points} points")
        if not gaps:
            st.markdown("No skill gaps.")

    st.subheader("Summary")
    st.text(result["summary"])

    st.subheader("Your level and the required level")
    st.plotly_chart(radar(result["skills"]), config={"displayModeBar": False})

    st.subheader("Skill details")
    columns = st.columns(3)
    for index, row in enumerate(result["skills"]):
        with columns[index % 3].container(border=True):
            st.markdown(f"**{row['skill']}** · {ICONS[row['status']]}")
            st.progress(row["current"] / 100, text=f"{row['current']} of {row['required']} required")
            # Model text is shown as plain text so it cannot add links or images.
            st.text(row["evidence"])
            if row["status"] != "strong" and row["subskills"]:
                st.text("\n".join(f"• {item}" for item in row["subskills"]))

    st.subheader("Learning roadmap")
    if not result["roadmap"]:
        st.info("No steps needed for this role.")
    for number, step in enumerate(result["roadmap"], 1):
        with st.container(border=True):
            st.text(f"{number}. {step['title']}  ({step['skill']}, about {step['hours']} hours)")
            st.text(step["outcome"])
            for resource in step["resources"]:
                st.markdown(f"- [{resource['title']}]({resource['url']}) ({resource['type']})")

    st.download_button("Export as PDF", build_pdf(result), "kaushalpath-results.pdf", "application/pdf")


def main() -> None:
    load_secrets()
    state = st.session_state
    state.setdefault("result", None)
    state.setdefault("used", 0)

    st.title("🧭 KaushalPath")
    st.markdown("**Find your skill gaps. Build your path.**")

    st.subheader("1. Your skills")
    resume = st.text_area("Resume text", max_chars=20_000, height=160, placeholder="Paste your resume here")
    selected = st.multiselect(
        "Select skills", all_skill_names(), accept_new_options=True, max_selections=80,
        help="You can also type a skill that is not in the list.",
    )
    level = st.radio("Your level in the selected skills", ["beginner", "intermediate", "advanced"], 1, horizontal=True)

    st.subheader("2. Select a role")
    role_id = st.selectbox("Role", list(ROLES), format_func=lambda key: ROLES[key]["title"])
    st.caption(ROLES[role_id]["blurb"])

    analyze_column, sample_column = st.columns([1, 4])
    if analyze_column.button("Analyze my skills", type="primary"):
        skills = [{"name": name[:60], "level": level} for name in selected]
        if not skills and not resume.strip():
            st.error("Add at least one skill or paste your resume.")
        elif not os.getenv("ANTHROPIC_API_KEY"):
            st.error("Live analysis is not set up: add ANTHROPIC_API_KEY. Try the sample result instead.")
        elif state.used >= MAX_ANALYSES:
            st.error(f"You have used all {MAX_ANALYSES} analyses for this visit.")
        else:
            state.used += 1
            state.result = None
            try:
                with st.spinner("Claude compares your skills with the role. This can take a minute."):
                    state.result = claude_service.analyze(role_id, skills, resume.strip())
            except claude_service.AnalysisError as exc:
                st.error(str(exc))
    if sample_column.button("Show sample result"):
        state.result = sample_result()

    st.caption("Your resume text is sent to the Claude API and is not stored by this app.")

    if state.result:
        st.subheader("3. Results")
        show_results(state.result)


main()
