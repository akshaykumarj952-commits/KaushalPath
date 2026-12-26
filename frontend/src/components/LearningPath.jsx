export default function LearningPath({ steps, totalHours }) {
  const longest = Math.max(1, ...steps.map((s) => s.hours));
  return (
    <div>
      <h2 className="font-medium">Learning roadmap</h2>
      <p className="mb-4 text-sm text-muted">
        {steps.length === 0
          ? "No roadmap steps: your skills meet the required level."
          : `${steps.length} ${steps.length === 1 ? "step" : "steps"}, about ${totalHours} hours in total`}
      </p>
      <ol className="relative ml-3 space-y-3 border-l border-line pl-6">
        {steps.map((step, i) => (
          <li key={i} className="relative">
            <span className="absolute -left-9 top-4 grid h-6 w-6 place-items-center rounded-full bg-violet-700 text-xs text-white">
              {i + 1}
            </span>
            <div className="card">
              <div className="flex flex-wrap items-baseline justify-between gap-2">
                <h3 className="font-medium">{step.title}</h3>
                <span className="text-xs text-muted">{step.skill} · about {step.hours} hours</span>
              </div>
              <div className="mt-2 h-1.5 rounded-full bg-line" aria-hidden="true">
                <div className="h-full rounded-full bg-violet-500" style={{ width: `${(step.hours / longest) * 100}%` }} />
              </div>
              <p className="mt-2 text-sm text-muted">{step.outcome}</p>
              <ul className="mt-3 space-y-1">
                {step.resources.map((r) => (
                  <li key={r.url} className="text-sm">
                    <span className="mr-2 rounded border border-line px-1.5 py-0.5 text-xs uppercase text-muted">{r.type}</span>
                    <a className="text-accent underline underline-offset-2" href={r.url} target="_blank" rel="noreferrer">
                      {r.title}
                    </a>
                    <span className="hidden break-all text-xs text-muted print:block">{r.url}</span>
                  </li>
                ))}
              </ul>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}
