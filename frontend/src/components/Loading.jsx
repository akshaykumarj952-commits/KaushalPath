import { useEffect, useState } from "react";

const STAGES = ["Reading your skills", "Comparing with the required skills", "Finding your gaps", "Building your learning roadmap"];

export default function Loading({ onCancel }) {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    const id = setInterval(() => setSeconds((s) => s + 1), 1000);
    return () => clearInterval(id);
  }, []);

  // Eases toward 95% so the bar never claims to be finished early.
  const progress = Math.round(95 * (1 - Math.exp(-seconds / 18)));
  const stage = STAGES[Math.min(Math.floor(seconds / 7), STAGES.length - 1)];

  return (
    <section className="mx-auto max-w-md py-20 text-center" aria-live="polite">
      <div className="mx-auto h-12 w-12 animate-spin rounded-full border-2 border-line border-t-violet-500" />
      <h1 className="mt-6 text-xl font-semibold">{stage}...</h1>
      <p className="mt-1 text-sm text-muted">Claude usually takes under a minute.</p>
      <div className="mt-6 h-1.5 overflow-hidden rounded-full bg-line" role="progressbar" aria-label="Analysis progress" aria-valuemin={0} aria-valuemax={100} aria-valuenow={progress}>
        <div className="h-full rounded-full bg-violet-500 transition-all duration-1000 ease-linear" style={{ width: `${progress}%` }} />
      </div>
      <button className="btn-ghost mt-8" onClick={onCancel}>Cancel</button>
    </section>
  );
}
