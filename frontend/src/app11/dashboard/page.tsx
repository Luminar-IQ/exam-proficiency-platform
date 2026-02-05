'use client';

import { useUserStats } from '@/hooks/useUserStats';

import { useRouter } from 'next/navigation';
const router = useRouter();

export default function DashboardPage() {
  const { data, loading } = useUserStats();
  
  if (loading) return <p>Loading dashboard...</p>;

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-bold">Your Readiness Dashboard</h1>

      {/* KPIs */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <StatCard title="Readiness" value={`${data.readinessScore}%`} />
        <StatCard title="Accuracy" value={`${data.accuracy}%`} />
        <StatCard title="XP" value={data.xp} />
        <StatCard title="Streak" value={`${data.streak}🔥`} />
      </div>

      {/* Weak Topics */}
      <div>
        <h2 className="text-xl font-semibold mb-2">Weak Topics</h2>

        {data.weakTopics.length === 0 ? (
          <p className="text-green-600">No weak topics 🎉</p>
        ) : (
          <ul className="space-y-2">
            {data.weakTopics.map((t: any) => (
              <li
    key={t.id}
    className="flex justify-between items-center p-3 border rounded"
  >
    <div>
      <p className="font-medium">{t.name}</p>
      <p className="text-sm text-red-600">Accuracy: {t.accuracy}%</p>
    </div>

    <button
      onClick={() => router.push(`/practice?topicId=${t.id}`)}
      className="px-3 py-1 text-sm bg-blue-600 text-white rounded"
    >
      Practice
    </button>
  </li>
))}
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}

function StatCard({ title, value }: { title: string; value: any }) {
  return (
    <div className="p-4 border rounded text-center">
      <p className="text-sm text-gray-500">{title}</p>
      <p className="text-2xl font-bold">{value}</p>
    </div>
  );
}
