export default function Home() {
  const exams = ['NEET', 'JEE', 'CBSE 10', 'CBSE 12', 'Cyber Security'];

  return (
    <main className="min-h-screen flex flex-col items-center justify-center">
      <h1 className="text-4xl font-bold mb-8">
        Exam Proficiency Platform
      </h1>

      <div className="grid grid-cols-2 gap-4">
        {exams.map(exam => (
          <button
            key={exam}
            className="px-6 py-4 bg-blue-600 text-white rounded-xl hover:bg-blue-700"
          >
            {exam}
          </button>
        ))}
      </div>
      <div className="flex flex-col items-center mt-6 space-y-2">
        <a href="/login" className="text-blue-600 mt-4">Login</a>
        <a href="/register" className="text-blue-600">Register</a>
      </div>
    </main>
  );
}
