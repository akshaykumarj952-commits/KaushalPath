import { lazy, Suspense, useCallback, useEffect, useRef, useState } from "react";
import { analyze, getRoles } from "./api.js";
import Layout from "./components/Layout.jsx";
import Loading from "./components/Loading.jsx";
import RoleSelector from "./components/RoleSelector.jsx";
import SkillInput from "./components/SkillInput.jsx";

// Charts are the largest part of the bundle, so they load only when needed.
const loadResults = () => import("./components/GapAnalysis.jsx");
const GapAnalysis = lazy(loadResults);

export default function App() {
  const [view, setView] = useState("landing"); // landing | input | role | loading | results
  const [catalog, setCatalog] = useState(null);
  const [skills, setSkills] = useState({}); // name -> level
  const [resume, setResume] = useState("");
  const [roleId, setRoleId] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const request = useRef(null);
  const firstView = useRef(true);

  const loadCatalog = useCallback(() => {
    setError("");
    getRoles().then(setCatalog).catch((e) => setError(e.message));
  }, []);

  useEffect(loadCatalog, [loadCatalog]);
  useEffect(() => {
    window.scrollTo(0, 0);
    // Move keyboard and screen reader focus to the new screen.
    if (firstView.current) firstView.current = false;
    else document.getElementById("main")?.focus({ preventScroll: true });
  }, [view]);

  function go(next) {
    setError("");
    setView(next);
  }

  function cancel() {
    request.current?.abort();
    go("role");
  }

  async function run() {
    const controller = new AbortController();
    request.current = controller;
    setError("");
    setView("loading");
    try {
      const payload = {
        role_id: roleId,
        skills: Object.entries(skills).map(([name, level]) => ({ name, level })),
        resume_text: resume,
      };
      const [data] = await Promise.all([analyze(payload, controller.signal), loadResults()]);
      if (controller.signal.aborted) return;
      setResult(data);
      setView("results");
    } catch (e) {
      if (controller.signal.aborted) return;
      setError(e.message);
      setView("role");
    }
  }

  function restart() {
    setSkills({});
    setResume("");
    setRoleId("");
    setResult(null);
    go("input");
  }

  const step = { input: 1, role: 2, loading: 3, results: 3 }[view];

  return (
    <Layout step={step} onHome={() => view !== "loading" && go("landing")}>
      {error && (
        <div role="alert" className="no-print mb-6 flex flex-wrap items-center justify-between gap-3 rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm">
          <span>{error}</span>
          {!catalog && (
            <button className="btn-ghost" onClick={loadCatalog}>Retry</button>
          )}
        </div>
      )}

      <div key={view} className="fade-in">
        {view === "landing" && <Landing onStart={() => go("input")} />}
        {view === "input" && (
          <SkillInput
            allSkills={catalog?.all_skills ?? []}
            skills={skills}
            setSkills={setSkills}
            resume={resume}
            setResume={setResume}
            onNext={() => go("role")}
          />
        )}
        {view === "role" && (
          <RoleSelector
            roles={catalog?.roles ?? []}
            selected={roleId}
            onSelect={setRoleId}
            onBack={() => go("input")}
            onAnalyze={run}
          />
        )}
        {view === "loading" && <Loading onCancel={cancel} />}
        {view === "results" && result && (
          <Suspense fallback={<p>Loading results...</p>}>
            <GapAnalysis result={result} onBack={() => go("role")} onRestart={restart} />
          </Suspense>
        )}
      </div>
    </Layout>
  );
}

function Landing({ onStart }) {
  const features = [
    ["Add your skills", "Paste your resume or select skills from a list."],
    ["Select a role", "Ten tech roles, each with a list of required skills."],
    ["See your results", "Skill match, charts and a learning roadmap with free resources."],
  ];
  return (
    <section className="py-10 text-center sm:py-20">
      <p className="mb-4 text-sm font-medium text-accent">AI skill gap analyzer for students</p>
      <h1 className="mx-auto max-w-3xl text-4xl font-semibold tracking-tight sm:text-6xl">
        Find your skill gaps.{" "}
        <span className="bg-gradient-to-r from-indigo-600 to-violet-600 dark:from-indigo-400 dark:to-violet-400 bg-clip-text text-transparent">Build your path.</span>
      </h1>
      <p className="mx-auto mt-5 max-w-xl text-muted">
        See how your skills compare with the role you want, and exactly what to learn next.
      </p>
      <button className="btn-primary mt-8 px-6 py-3 text-base" onClick={onStart}>Get started</button>
      <div className="mt-16 grid gap-4 text-left sm:grid-cols-3">
        {features.map(([title, text], i) => (
          <div key={title} className="card">
            <span className="text-sm text-accent">0{i + 1}</span>
            <h2 className="mt-2 font-medium">{title}</h2>
            <p className="mt-1 text-sm text-muted">{text}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
