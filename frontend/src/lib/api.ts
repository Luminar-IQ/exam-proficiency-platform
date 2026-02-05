
export async function startPractice(topicId: number) {
  const res = await fetch('http://localhost:3001/quiz/start', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topicId }),
  });

  if (!res.ok) throw new Error('Failed to start practice');
  return res.json();
}
