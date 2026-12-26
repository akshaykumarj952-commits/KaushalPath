import { useState } from "react";

const STEPS = ["Your skills", "Select role", "Results"];

export default function Layout({ step, onHome, children }) {
  const [dark, setDark] = useState(() => document.documentElement.classList.contains("dark"));

  function toggleTheme() {
    const next = !dark;
    document.documentElement.classList.toggle("dark", next);
    try {
      localStorage.setItem("theme", next ? "dark" : "light");
    } catch {}
    setDark(next);
  }

  return (
    <div className="min-h-screen">
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:z-10 focus:rounded-lg focus:bg-violet-700 focus:px-3 focus:py-2 focus:text-white">
        Skip to content
      </a>
      <header className="no-print border-b border-line">
        <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-3">
          <button onClick={onHome} className="flex items-center gap-2 font-semibold tracking-tight">
            <span className="grid h-7 w-7 place-items-center rounded-md bg-violet-700 text-sm text-white">K</span>
            KaushalPath
          </button>
          <button className="btn-ghost" onClick={toggleTheme}>{dark ? "Light mode" : "Dark mode"}</button>
        </div>
      </header>

      <main id="main" tabIndex={-1} className="mx-auto max-w-5xl px-4 py-8 outline-none">
        {step && (
          <ol className="no-print mb-8 grid grid-cols-3 gap-2" aria-label="Progress">
            {STEPS.map((label, i) => (
              <li key={label} aria-current={step === i + 1 ? "step" : undefined}>
                <div className={`h-1 rounded-full transition-colors duration-500 ${i < step ? "bg-violet-500" : "bg-line"}`} />
                <p className={`mt-2 text-xs sm:text-sm ${step === i + 1 ? "font-medium" : "text-muted"}`}>
                  {i + 1}. {label}
                </p>
              </li>
            ))}
          </ol>
        )}
        {children}
      </main>
    </div>
  );
}
