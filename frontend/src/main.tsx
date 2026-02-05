import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import { initialDomains } from './config';

function App() {
  const [selectedDomain, setSelectedDomain] = useState('NEET');
  const domains = initialDomains;

  return (
    <main style={{ fontFamily: 'sans-serif', maxWidth: 760, margin: '2rem auto', lineHeight: 1.5 }}>
      <h1>Exam Proficiency Platform</h1>
      <p>Adaptive competency quiz with gamification and AI-powered explanations.</p>

      <section>
        <h2>Start Assessment</h2>
        <label htmlFor="domain">Select Domain: </label>
        <select id="domain" value={selectedDomain} onChange={(e) => setSelectedDomain(e.target.value)}>
          {domains.map((domain) => (
            <option key={domain} value={domain}>{domain}</option>
          ))}
        </select>
        <p>Current Domain: <strong>{selectedDomain}</strong></p>
      </section>

      <section>
        <h2>Gamification</h2>
        <ul>
          <li>Level progression based on accuracy and consistency</li>
          <li>Progress bar and reward points for each correct answer</li>
          <li>Free/Paid subscription gating for premium difficulty sets</li>
        </ul>
      </section>
    </main>
  );
}

createRoot(document.getElementById('root')!).render(<App />);
