import { DashboardHero } from "@/components/dashboard-hero";
import { HealthCard } from "@/components/health-card";
import { getAppConfig } from "@/lib/config";

const sections = [
  {
    title: "Market Data",
    body: "Prepare symbol search, historical prices, and daily ingestion jobs.",
  },
  {
    title: "Forecast Engine",
    body: "Train a baseline model, evaluate it, and expose forecast results.",
  },
  {
    title: "User Experience",
    body: "Build dashboards, stock detail pages, and clear model disclaimers.",
  },
];

export default function HomePage() {
  const config = getAppConfig();

  return (
    <main className="page-shell">
      <DashboardHero apiBaseUrl={config.apiBaseUrl} />

      <section className="grid-section">
        {sections.map((section) => (
          <article key={section.title} className="panel">
            <p className="eyebrow">{section.title}</p>
            <h2>{section.title}</h2>
            <p>{section.body}</p>
          </article>
        ))}
      </section>

      <section className="grid-section">
        <HealthCard
          title="API Target"
          value={config.apiBaseUrl}
          description="Frontend requests will point here once API routes are ready."
        />
        <HealthCard
          title="Forecast Horizon"
          value="7-30 days"
          description="Initial MVP target from the planning document."
        />
        <HealthCard
          title="Disclaimer"
          value="Required"
          description="Forecast output must not be presented as investment advice."
        />
      </section>
    </main>
  );
}
