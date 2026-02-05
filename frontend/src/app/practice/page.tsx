
'use client';

import { useEffect, useState } from 'react';
import { startPractice } from '@/lib/api';

export default function PracticePage() {
  const [questions, setQuestions] = useState<any[]>([]);

  useEffect(() => {
    startPractice(1).then((data) => setQuestions(data.questions));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h1>Practice</h1>
      {questions.map((q) => (
        <div key={q.id}>
          <p>{q.question}</p>
        </div>
      ))}
    </div>
  );
}
