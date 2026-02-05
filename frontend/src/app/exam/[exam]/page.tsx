'use client';

import { useEffect, useState } from 'react';
import { apiFetch } from '@/lib/api';
import { useParams, useRouter } from 'next/navigation';

export default function ExamTopicsPage() {
  const { exam } = useParams();
  const router = useRouter();
  const [topics, setTopics] = useState([]);

  useEffect(() => {
    apiFetch(`/topics?exam=${exam}`).then(setTopics);
  }, []);

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">
        {exam} Topics
      </h1>

      <div className="grid grid-cols-3 gap-4">
        {topics.map((t: any) => (
          <button
            key={t.id}
            className="bg-white p-4 rounded-xl shadow hover:bg-blue-50"
            onClick={() => router.push(`/quiz/${t.id}`)}
          >
            {t.name}
          </button>
        ))}
      </div>
    </div>
  );
}
