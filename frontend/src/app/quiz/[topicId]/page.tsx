'use client';

import { useEffect, useState } from 'react';
import { apiFetch } from '@/lib/api';
import { useParams } from 'next/navigation';

export default function QuizPage() {
  const { topicId } = useParams();
  const [question, setQuestion] = useState<any>(null);
  const [selected, setSelected] = useState<number | null>(null);
  const [feedback, setFeedback] = useState<string | null>(null);

  async function loadQuestion() {
    const q = await apiFetch(`/quiz/start/${topicId}`);
    setQuestion(q);
    setSelected(null);
    setFeedback(null);
  }

  async function submitAnswer() {
    const res = await apiFetch('/quiz/submit', {
      method: 'POST',
      body: JSON.stringify({
        questionId: question.id,
        selectedIndex: selected,
      }),
    });

    setFeedback(
      res.correct
        ? '✅ Correct!'
        : `❌ Wrong. ${res.explanation}`,
    );

    setTimeout(loadQuestion, 2000);
  }

  useEffect(() => {
    loadQuestion();
  }, []);

  if (!question) return <p>Loading...</p>;

  return (
    <div className="p-6 max-w-2xl mx-auto">
      <h2 className="text-xl font-semibold mb-4">
        {question.text}
      </h2>

      {question.options.map((opt: string, i: number) => (
        <button
          key={i}
          className={`block w-full text-left p-3 mb-2 rounded border
            ${
              selected === i
                ? 'bg-blue-100 border-blue-500'
                : 'bg-white'
            }`}
          onClick={() => setSelected(i)}
        >
          {opt}
        </button>
      ))}

      <button
        disabled={selected === null}
        onClick={submitAnswer}
        className="mt-4 px-6 py-2 bg-green-600 text-white rounded"
      >
        Submit
      </button>

      {feedback && (
        <p className="mt-4 font-semibold">{feedback}</p>
      )}
    </div>
  );
}
