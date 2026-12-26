import { Legend, PolarAngleAxis, PolarGrid, PolarRadiusAxis, Radar, RadarChart, ResponsiveContainer, Tooltip } from "recharts";

// Long skill names are split over two lines so they are not cut off on small screens.
function SkillLabel({ x, y, textAnchor, payload }) {
  const lines = payload.value.length > 10 ? payload.value.split(/(?<=\/)| /) : [payload.value];
  return (
    <text x={x} y={y} textAnchor={textAnchor} fontSize={11} fill="rgb(var(--muted))">
      {lines.map((line, i) => (
        <tspan key={i} x={x} dy={i === 0 ? 0 : 12}>{line}</tspan>
      ))}
    </text>
  );
}

export default function SkillRadar({ skills }) {
  // A smaller radius on phones leaves room for the skill names.
  const wide = window.matchMedia("(min-width: 640px)").matches;
  return (
    <div
      className="radar-box mx-auto h-80 max-w-xl sm:h-96"
      role="img"
      aria-label="Radar chart of your level and the required level for each skill. The same numbers are listed in the skill details."
    >
      <ResponsiveContainer width="100%" height="100%">
        <RadarChart data={skills} outerRadius={wide ? "72%" : "52%"}>
          <PolarGrid stroke="rgb(var(--line))" />
          <PolarAngleAxis dataKey="skill" tick={<SkillLabel />} />
          <PolarRadiusAxis domain={[0, 100]} tick={false} axisLine={false} />
          <Radar name="Required level" dataKey="required" stroke="#8b95a7" strokeDasharray="4 4" fill="#8b95a7" fillOpacity={0.08} isAnimationActive={false} />
          <Radar name="Your level" dataKey="current" stroke="#8b5cf6" strokeWidth={2} fill="#8b5cf6" fillOpacity={0.35} isAnimationActive={false} />
          <Tooltip contentStyle={{ background: "rgb(var(--card))", border: "1px solid rgb(var(--line))", borderRadius: 8 }} />
          <Legend formatter={(value) => <span style={{ color: "rgb(var(--fg))" }}>{value}</span>} wrapperStyle={{ fontSize: 12 }} />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
}
