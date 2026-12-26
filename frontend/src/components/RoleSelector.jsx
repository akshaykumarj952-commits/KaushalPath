export default function RoleSelector({ roles, selected, onSelect, onBack, onAnalyze }) {
  return (
    <section>
      <h1 className="text-2xl font-semibold tracking-tight">Where do you want to go?</h1>
      <p className="mt-1 text-sm text-muted">Select the role to compare your skills with.</p>

      <div className="mt-5 grid gap-3 sm:grid-cols-2">
        {roles.map((role) => (
          <button
            key={role.id}
            aria-pressed={selected === role.id}
            onClick={() => onSelect(role.id)}
            className={`card text-left transition hover:border-violet-500 ${
              selected === role.id ? "border-violet-500 bg-violet-500/10" : ""
            }`}
          >
            <h2 className="font-medium">{role.title}</h2>
            <p className="mt-1 text-sm text-muted">{role.blurb}</p>
            <p className="mt-3 text-xs text-muted">{role.skills.join(" · ")}</p>
          </button>
        ))}
      </div>

      <div className="mt-6 flex justify-between">
        <button className="btn-ghost" onClick={onBack}>Back</button>
        <button className="btn-primary" disabled={!selected} onClick={onAnalyze}>Analyze my skills</button>
      </div>
    </section>
  );
}
