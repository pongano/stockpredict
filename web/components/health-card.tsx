type HealthCardProps = {
  title: string;
  value: string;
  description: string;
};

export function HealthCard({ title, value, description }: HealthCardProps) {
  return (
    <article className="health-card">
      <h3>{title}</h3>
      <strong>{value}</strong>
      <p>{description}</p>
    </article>
  );
}
