type StatCardProps = {
  title: string;
  value: string | number;
};

export function StatCard({ title, value }: StatCardProps) {
  return (
    <article className="card stat-card">
      <h3>{title}</h3>
      <strong>{value}</strong>
    </article>
  );
}
