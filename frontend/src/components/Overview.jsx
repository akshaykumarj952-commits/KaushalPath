import { STATUS } from "./status.js";

function MatchRing({ percent }) {
  const length = 2 * Math.PI * 52;
  return (
    <div className="relative mx-auto h-40 w-40">
      <svg viewBox="0 0 120 120" className="h-full w-full -rotate-90" aria-hidden="true">
        <circle cx="60" cy="60" r="52" fill="none" strokeWidth="10" stroke="rgb(var(--line))" />
        <circle cx="60" cy="60" r="52" fill="none" strokeWidth="10" stroke="#8b5cf6" strokeLinecap="round" strokeDasharray={`${(percent / 100) * length} ${length}`} />
      </svg>
      <span className="absolute inset-0 grid place-items-center text-4xl font-semibold tracking-tight">{percent}%</span>
    </div>
  );
}

export default function Overview({ result }) {
  const { match_percent, readiness_score, skills, total_hours } = result;
  const count = (status) => skills.filter((s) => s.status === status).length;
  const gaps = skills
    .map((s) => ({ ...s, gap: s.required - s.current }))
    .filter((s) => s.gap > 0)
    .sort((a, b) => b.gap - a.gap)
    .slice(0, 3);

  return (
    <div className="grid gap-4 md:grid-cols-3 print:grid-cols-3">
      <div className="card text-center">
        <h2 className="mb-3 text-sm text-muted">Skill match</h2>
        <MatchRing percent={match_percent} />
        <p className="mt-3 text-sm text-muted">Readiness score: {readiness_score} of 100</p>
      </div>

      <div className="card">
        <h2 className="text-sm text-muted">Skill status</h2>
        <div className="mt-4 flex h-3 gap-0.5 overflow-hidden rounded-full" aria-hidden="true">
          {Object.entries(STATUS).map(([key, style]) =>
            count(key) ? <div key={key} className={style.bar} style={{ flexGrow: count(key) }} /> : null,
          )}
        </div>
        <ul className="mt-4 space-y-3">
          {Object.entries(STATUS).map(([key, style]) => (
            <li key={key} className="flex items-center justify-between text-sm">
              <span className="flex items-center gap-2">
                <span className={`h-2.5 w-2.5 rounded-full ${style.bar}`} />
                {style.label}
              </span>
              <span className="text-lg font-semibold">{count(key)}</span>
            </li>
          ))}
        </ul>
        <p className="mt-4 border-t border-line pt-3 text-sm text-muted">Learning roadmap: about {total_hours} hours</p>
      </div>

      <div className="card">
        <h2 className="text-sm text-muted">Largest skill gaps</h2>
        {gaps.length === 0 ? (
          <p className="mt-4 text-sm">You meet the required level for every skill.</p>
        ) : (
          <ol className="mt-4 space-y-4">
            {gaps.map((s) => (
              <li key={s.skill}>
                <div className="flex justify-between gap-2 text-sm">
                  <span className="font-medium">{s.skill}</span>
                  <span className="whitespace-nowrap text-muted">{s.gap} points</span>
                </div>
                <div className="mt-1.5 h-2 rounded-full bg-line" aria-hidden="true">
                  <div className="h-full rounded-full bg-violet-500" style={{ width: `${(s.gap / gaps[0].gap) * 100}%` }} />
                </div>
              </li>
            ))}
          </ol>
        )}
      </div>
    </div>
  );
}
