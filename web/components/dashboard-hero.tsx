type DashboardHeroProps = {
  apiBaseUrl: string;
};

export function DashboardHero({ apiBaseUrl }: DashboardHeroProps) {
  return (
    <section className="hero">
      <p className="eyebrow">Stock Forecast MVP</p>
      <h1>Forecast stocks with a web app built for iteration.</h1>
      <p>
        This scaffold gives the project a clean starting point for market data
        ingestion, baseline forecasting, and a frontend that can visualize both
        historical prices and projected trends.
      </p>

      <div className="hero-meta">
        <code>API Base URL: {apiBaseUrl}</code>
        <code>Next step: connect symbol search, price history, and forecast data</code>
      </div>
    </section>
  );
}
