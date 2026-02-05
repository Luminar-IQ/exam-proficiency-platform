import ProtectedRoute from '@/components/ProtectedRoute';
import { useEffect, useState } from 'react';
import { apiFetch } from '@/lib/api';

export default function Dashboard() {
  return (
    <ProtectedRoute>
      <div className="min-h-screen p-6">
        <h1 className="text-3xl font-bold mb-4">
          Student Dashboard
        </h1>

        <div className="grid grid-cols-3 gap-4">
          <div className="bg-white p-4 rounded-xl shadow">
            Readiness Score
          </div>
          <div className="bg-white p-4 rounded-xl shadow">
            Latest Assessment
          </div>
          <div className="bg-white p-4 rounded-xl shadow">
            Progress
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );

  export default function DashboardPage() {
  const [stats, setStats] = useState<any>(null);

  useEffect(() => {
    apiFetch('/users/me/stats').then(setStats);
  }, []);

  if (!stats) return <p>Loading dashboard...</p>;

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-3xl font-bold">Your Readiness Dashboard</h1>

      {/* Overall Score */}
      <div className="bg-gradient-to-r from-green-500 to-emerald-600 text-white p-6 rounded-2xl">
        <p className="text-lg">Overall Readiness</p>
        <p className="text-4xl font-bold">
          {stats.readinessScore}%
        </p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-3 gap-4">
        <StatCard label="Accuracy" value={`${stats.accuracy}%`} />
        <StatCard label="XP" value={stats.xp} />
        <StatCard label="Current Streak" value={`🔥 ${stats.streak}`} />
      </div>

      {/* Weak Topics */}
      <div>
        <h2 className="text-xl font-semibold mb-3">
          Topics to Improve
        </h2>

        <div className="space-y-2">
          {stats.weakTopics.map((t: any) => (
            <div
              key={t.id}
              className="p-4 bg-red-50 border-l-4 border-red-500 rounded"
            >
              <p className="font-medium">{t.name}</p>
              <p className="text-sm text-gray-600">
                Accuracy: {t.accuracy}%
              </p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

function StatCard({ label, value }: any) {
  return (
    <div className="bg-white shadow rounded-xl p-4">
      <p className="text-gray-500 text-sm">{label}</p>
      <p className="text-2xl font-bold">{value}</p>
    </div>
  );
}
}
