import LearningPath from "./LearningPath.jsx";
import Overview from "./Overview.jsx";
import SkillRadar from "./SkillRadar.jsx";
import { STATUS } from "./status.js";

export default function GapAnalysis({ result, onBack, onRestart }) {
  const { role, summary, extracted_skills, skills, roadmap, total_hours } = result;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">Your {role} results</h1>
          <p className="text-xs text-muted">KaushalPath · scores are AI estimates, not a formal assessment</p>
        </div>
        <div className="no-print flex flex-wrap gap-2">
          <button className="btn-ghost" onClick={onBack}>Try another role</button>
          <button className="btn-ghost" onClick={onRestart}>Start over</button>
          <button className="btn-primary" onClick={() => window.print()}>Export as PDF</button>
        </div>
      </div>

      <Overview result={result} />

      <div className="card">
        <h2 className="font-medium">Summary</h2>
        <p className="mt-2 text-sm leading-relaxed">{summary}</p>
        {extracted_skills.length > 0 && (
          <>
            <h3 className="mt-4 text-xs font-medium text-muted">Skills found in your input</h3>
            <div className="mt-2 flex flex-wrap gap-1.5">
              {extracted_skills.map((s, i) => (
                <span key={`${s}-${i}`} className="rounded-full border border-line px-2.5 py-0.5 text-xs">{s}</span>
              ))}
            </div>
          </>
        )}
      </div>

      <div className="card">
        <h2 className="font-medium">Your level and the required level</h2>
        <SkillRadar skills={skills} />
      </div>

      <div>
        <h2 className="mb-3 font-medium">Skill details</h2>
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {skills.map((s) => {
            const style = STATUS[s.status];
            return (
              <div key={s.skill} className={`card ${style.card}`}>
                <div className="flex items-start justify-between gap-2">
                  <h3 className="font-medium">{s.skill}</h3>
                  <span className={`rounded-full px-2 py-0.5 text-xs font-medium ${style.badge}`}>{style.label}</span>
                </div>
                <div className="relative mt-3 h-1.5 rounded-full bg-line">
                  <div className={`h-full rounded-full ${style.bar}`} style={{ width: `${s.current}%` }} />
                  <span className="absolute -top-0.5 h-2.5 w-0.5 bg-fg" style={{ left: `${s.required}%` }} title="Required level" />
                </div>
                <p className="mt-1.5 text-xs text-muted">{s.current} of {s.required} required</p>
                <p className="mt-2 text-sm text-muted">{s.evidence}</p>
                {s.status !== "strong" && s.subskills.length > 0 && (
                  <ul className="mt-2 list-disc pl-4 text-sm">
                    {s.subskills.map((sub, i) => <li key={i}>{sub}</li>)}
                  </ul>
                )}
              </div>
            );
          })}
        </div>
      </div>

      <LearningPath steps={roadmap} totalHours={total_hours} />
    </div>
  );
}
