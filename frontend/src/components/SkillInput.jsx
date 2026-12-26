import { useState } from "react";

const LEVELS = ["beginner", "intermediate", "advanced"];
const MAX_RESUME = 20000;

export default function SkillInput({ allSkills, skills, setSkills, resume, setResume, onNext }) {
  const [mode, setMode] = useState("resume");
  const [custom, setCustom] = useState("");

  const names = [...new Set([...allSkills, ...Object.keys(skills)])];
  const count = Object.keys(skills).length;
  const ready = count > 0 || resume.trim().length > 0;

  function toggle(name) {
    const next = { ...skills };
    if (next[name]) delete next[name];
    else next[name] = "intermediate";
    setSkills(next);
  }

  function addCustom(event) {
    event.preventDefault();
    const name = custom.trim();
    const existing = names.find((n) => n.toLowerCase() === name.toLowerCase());
    if (name) setSkills({ ...skills, [existing ?? name]: skills[existing ?? name] ?? "intermediate" });
    setCustom("");
  }

  return (
    <section>
      <h1 className="text-2xl font-semibold tracking-tight">What can you do today?</h1>
      <p className="mt-1 text-sm text-muted">Paste your resume, select skills, or do both.</p>

      <div className="mt-5 inline-flex rounded-lg border border-line p-1" role="group" aria-label="Input mode">
        {[["resume", "Paste resume"], ["manual", `Select skills${count ? ` (${count})` : ""}`]].map(([id, label]) => (
          <button
            key={id}
            aria-pressed={mode === id}
            onClick={() => setMode(id)}
            className={`btn ${mode === id ? "bg-violet-700 text-white" : "text-muted"}`}
          >
            {label}
          </button>
        ))}
      </div>

      <div className="card mt-4">
        {mode === "resume" ? (
          <>
            <label htmlFor="resume" className="text-sm font-medium">Resume text</label>
            <textarea
              id="resume"
              className="field mt-2 h-64 resize-y"
              maxLength={MAX_RESUME}
              value={resume}
              onChange={(e) => setResume(e.target.value)}
              placeholder="Paste your skills, projects, coursework and experience..."
            />
            <p className="mt-2 text-xs text-muted">
              {resume.length.toLocaleString()} / {MAX_RESUME.toLocaleString()} characters. Sent to the Claude API for
              analysis and not stored by this app. Remove your phone number and address if you like.
            </p>
          </>
        ) : (
          <>
            <div className="flex flex-wrap gap-2">
              {names.map((name) => (
                <button
                  key={name}
                  aria-pressed={!!skills[name]}
                  onClick={() => toggle(name)}
                  className={`rounded-full border px-3 py-1.5 text-sm transition ${
                    skills[name] ? "border-violet-500 bg-violet-500/15" : "border-line text-muted hover:border-violet-500"
                  }`}
                >
                  {name}
                </button>
              ))}
            </div>

            <form onSubmit={addCustom} className="mt-4 flex gap-2">
              <input className="field" value={custom} maxLength={60} onChange={(e) => setCustom(e.target.value)} placeholder="Add another skill" aria-label="Add another skill" />
              <button className="btn-ghost" disabled={!custom.trim()}>Add</button>
            </form>

            {count > 0 && (
              <ul className="mt-5 grid gap-2 sm:grid-cols-2">
                {Object.entries(skills).map(([name, level]) => (
                  <li key={name} className="flex items-center justify-between gap-3 rounded-lg border border-line px-3 py-2 text-sm">
                    <span className="min-w-0 truncate">{name}</span>
                    <select
                      aria-label={`${name} level`}
                      className="field w-auto py-1"
                      value={level}
                      onChange={(e) => setSkills({ ...skills, [name]: e.target.value })}
                    >
                      {LEVELS.map((l) => (
                        <option key={l} value={l}>{l}</option>
                      ))}
                    </select>
                  </li>
                ))}
              </ul>
            )}
          </>
        )}
      </div>

      <div className="mt-6 flex justify-end">
        <button className="btn-primary" disabled={!ready} onClick={onNext}>Select a role</button>
      </div>
    </section>
  );
}
