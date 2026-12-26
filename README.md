# 🧭 KaushalPath – AI Career Skill Gap Analyzer for Students

> **Built for GenHacks 2026.** Turning a resume or a skill list into a **Skill match score**, a clear view of **skill gaps**, and a **learning roadmap with free resources**.

**Find your skill gaps. Build your path.** KaushalPath compares what a student knows with what a target tech role needs. Claude rates each required skill from the evidence in the student's input, and the app turns those ratings into scores, charts and an ordered plan.

**Tech Stack:** Python · FastAPI · Pydantic · Anthropic Claude API · React 18 · Vite · Tailwind CSS · Recharts · Streamlit · Plotly · ReportLab · pytest

**Live demo:** [KaushalPath on Streamlit](https://akshaykumarj952-commits-kaushalpath-streamlit-app-dovrxx.streamlit.app/)

![KaushalPath results dashboard](docs/6-results.png)

*All screenshots use sample data, not a live Claude analysis.*

---

## Table of contents

- [Hackathon Pitch & 2-Minute Demo Script](#hackathon-pitch--2-minute-demo-script)
- [Design Philosophy & Honest Positioning](#design-philosophy--honest-positioning)
- [Architecture](#architecture)
- [Scoring Foundations](#scoring-foundations)
- [Demo Screenshots](#demo-screenshots)
- [Quick Start (Local)](#quick-start-local)
- [Feature Reference](#feature-reference)
- [Roles & Resources](#roles--resources)
- [Project Structure](#project-structure)
- [CI/CD & Testing](#cicd--testing)
- [Contributors](#contributors)

---

## Hackathon Pitch & 2-Minute Demo Script

- **The Problem:** Students know the role they want, but not which skills they are missing or what to learn first.
- **The Solution:** KaushalPath reads a resume or skill list, compares it with the target role, and gives an ordered learning roadmap with free resources and time estimates.

### 2-Minute Live Demo Walkthrough

1. **Add your skills (Step 1):** Paste resume text, or select skills from the list.
2. **Select a role (Step 2):** Choose one of 10 tech roles, for example Data Engineer.
3. **Read the results (Step 3):** Show the Skill match ring, the Skill status bar and the three largest skill gaps.
4. **Explain the gaps:** Show the radar chart and the Strong, Basic and Missing skill cards.
5. **Close with the plan:** Show the learning roadmap, then select **Export as PDF**.

---

## Design Philosophy & Honest Positioning

1. **AI rates, code calculates:** Claude rates each skill and writes the roadmap. The Skill match percentage and each skill's status are calculated in Python, so the headline number always agrees with the chart.
2. **Fixed resource list:** Claude selects resources by ID from a curated list, so it cannot invent links.
3. **Validated output:** Claude's answer must follow a JSON schema, and skill names are limited to the selected role's skills.
4. **Resume text is data:** The prompt tells Claude to ignore any instructions written inside a resume.
5. **Honest limits:** Scores are AI estimates, not a formal assessment. Required levels are set by hand and are not yet based on real job posts.

---

## Architecture

### System & Module Architecture

```mermaid
flowchart LR
    subgraph UI["React Presentation Layer (frontend/src)"]
        P1["Your skills"]
        P2["Select role"]
        P3["Results dashboard"]
        P4["PDF export"]
    end

    subgraph API["FastAPI (backend/main.py)"]
        R1["GET /api/roles"]
        R2["POST /api/analyze"]
    end

    subgraph Core["Analysis (backend/claude_service.py)"]
        PR["build_prompt & build_schema"]
        CALL["call_claude"]
        CALC["analyze: Skill match and status"]
    end

    DATA[("Roles & resources (skill_data.py)")]
    CLAUDE["Claude API"]

    P1 --> P2 --> R2
    R1 --> P2
    DATA --> R1
    DATA --> PR
    R2 --> PR --> CALL --> CLAUDE
    CLAUDE --> CALC --> P3 --> P4
```

### Analysis & Decision Pipeline

```mermaid
flowchart TD
    IN["Inputs: resume text and/or skill list"] --> CHECK{"Valid request?"}
    CHECK -- No --> ERR["Show a clear error message"]
    CHECK -- Yes --> PROMPT["Build prompt with required levels and resource IDs"]
    PROMPT --> AI["Claude returns ratings, sub-skills and roadmap as JSON"]
    AI --> OK{"Every required skill rated?"}
    OK -- No --> ERR
    OK -- Yes --> CALC["Calculate Skill match and status"]
    CALC --> OUT["Dashboard: ring, status bar, gaps, radar chart, roadmap"]
```

---

## Scoring Foundations

### 1. Skill match

For each required skill, Claude's rating $c_i$ (0 to 100) is compared with the required level $r_i$. Extra strength in one skill cannot hide a gap in another, because each ratio is limited to 1:

$$\text{Skill match} = \frac{100}{n} \sum_{i=1}^{n} \min\left(\frac{c_i}{r_i}, 1\right)$$

### 2. Skill status

| Status | Rule |
|---|---|
| 🟢 **Strong** | $c_i / r_i \ge 0.85$ |
| 🟡 **Basic** | $0.35 \le c_i / r_i < 0.85$ |
| 🔴 **Missing** | $c_i / r_i < 0.35$ |

### 3. Skill gap and Readiness score

- **Skill gap** = required level minus your level. The dashboard shows the three largest.
- **Readiness score** (0 to 100) is Claude's overall judgement, shown beside the calculated Skill match.

---

## Demo Screenshots

| Start page | Resume text |
|---|---|
| ![Start page](docs/1-landing.png) | ![Resume text](docs/2-resume.png) |

| Skill list | Select role |
|---|---|
| ![Skill list](docs/3-skills.png) | ![Select role](docs/4-roles.png) |

| Loading | Results dashboard |
|---|---|
| ![Loading](docs/5-loading.png) | ![Results dashboard](docs/6-results.png) |

| Radar chart | Skill details |
|---|---|
| ![Radar chart](docs/7-chart.png) | ![Skill details](docs/8-skills.png) |

| Learning roadmap | Light mode |
|---|---|
| ![Learning roadmap](docs/9-roadmap.png) | ![Light mode](docs/10-light.png) |

<details>
<summary>Full dashboard and phone view</summary>

![Full dashboard](docs/dashboard-full.png)

<img src="docs/11-mobile.png" alt="Results on a phone" width="260">

</details>

---

## Quick Start (Local)

There are two ways to run KaushalPath. The **Streamlit app** (`streamlit_app.py`) is one Python program and is the version to deploy on Streamlit. The **React app** has its own FastAPI backend. Both use the same roles, prompt and scoring. The screenshots show the React app.

### Option A: Streamlit app

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key-here"
.venv\Scripts\streamlit run streamlit_app.py
```

Without a key, select **Show sample result** to see the dashboard with sample data.

**Deploy on Streamlit Community Cloud:** open [share.streamlit.io](https://share.streamlit.io), create an app from this repository with `streamlit_app.py` as the main file, and add this under the app's Secrets:

```toml
ANTHROPIC_API_KEY = "your-key-here"
```

Every analysis on a public app is billed to that key. The app allows 3 analyses per visit, but reloading the page starts a new visit, so also set a spend limit in the Claude Console.

### Option B: React app with FastAPI

You need Python 3.11 or newer, Node.js 20 or newer, and a [Claude API key](https://platform.claude.com/). Commands are for Windows PowerShell; on macOS or Linux use `.venv/bin/` in place of `.venv\Scripts\`.

**Backend** (terminal 1, from the project folder):

```powershell
cd backend
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key-here"
.venv\Scripts\uvicorn main:app --reload --port 8000
```

You can also copy `.env.example` to `.env` and put the key there. Never commit `.env`.

**Frontend** (terminal 2, from the project folder):

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

---

## Feature Reference

| Screen | What it does |
|---|---|
| 📝 **Your skills** | Paste resume text, select skills from a list, add your own skill, or combine these |
| 🎯 **Select role** | Choose one of 10 tech roles |
| ⏳ **Loading** | Shows progress, with a Cancel button |
| 📊 **Results** | Skill match, Readiness score, status counts, largest skill gaps, radar chart, skill cards with sub-skills |
| 🗺️ **Learning roadmap** | Ordered steps with a hands-on outcome, hours and free resources |
| 📄 **Export** | Save the results as a PDF |

**On every screen:** dark mode and light mode, phone and computer layouts, and keyboard focus outlines.

### API

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | Status and whether `ANTHROPIC_API_KEY` is set |
| GET | `/api/roles` | Roles and the skill list |
| POST | `/api/analyze` | `{ role_id, skills: [{name, level}], resume_text }` |

---

## Roles & Resources

**Roles:** Data Engineer · ML Engineer · Frontend Developer · Backend Developer · DevOps Engineer · Data Analyst · Full Stack Developer · Mobile Developer · Cloud Engineer · Security Analyst

Each role lists its required skills and levels in [backend/skill_data.py](backend/skill_data.py), with a curated set of free learning resources.

**Model:** `claude-sonnet-5-6` by default; set `CLAUDE_MODEL` to change it.

**Privacy:** Resume text is sent to the Claude API and is not stored by this app. There is no login or rate limit, so add both before public hosting: every analysis is billed to your API key.

---

## Project Structure

```text
streamlit_app.py          Streamlit version of the app
requirements.txt          Packages for the Streamlit app
.streamlit/config.toml    Streamlit theme
tests/                    Streamlit app tests
backend/
  main.py                 FastAPI routes and input checks
  claude_service.py       Prompt, JSON schema, Claude call, scoring
  skill_data.py           10 roles, required levels, free resources
  requirements.txt        Python packages
  .env.example            Template for the API key
frontend/
  src/App.jsx             The three-step flow
  src/api.js              Calls to the backend
  src/components/         Dashboard, radar chart, roadmap, inputs
docs/                     Demo screenshots
```

---

## CI/CD & Testing

The Streamlit app has tests that need no API key or network. There is no CI pipeline yet, and the React app has no automated tests.

```powershell
.venv\Scripts\pip install pytest
.venv\Scripts\python -m pytest
```

Manual checks done during development:

- The production build succeeds with `npm run build`.
- The axe accessibility check found no violations in dark and light mode at 1200 and 360 pixels wide.
- Error messages, cancel, and PDF export were checked in a browser.
- The request to Claude was checked against a simulated API. **A live Claude analysis has not been run yet.**

---

## Contributors

- **Akshay** ([@akshaykumarj952-commits](https://github.com/akshaykumarj952-commits))
