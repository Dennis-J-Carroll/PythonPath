import { useState } from 'react';
import { CheckCircle, XCircle } from 'lucide-react';

function CodeCompletion({ exercise, result, onComplete }) {
  const [code, setCode] = useState('');
  const [submitted, setSubmitted] = useState(result !== undefined);

  const handleSubmit = () => {
    if (!code.trim()) return;
    const normalizedAnswer = code.trim().replace(/\s+/g, ' ');
    const normalizedCorrect = exercise.correct_answer.trim().replace(/\s+/g, ' ');
    const isCorrect = normalizedAnswer === normalizedCorrect;
    setSubmitted(true);
    onComplete(isCorrect);
  };

  return (
    <div className={`exercise-container ${submitted ? (result ? 'correct' : 'incorrect') : ''}`}>
      <span className="exercise-type-badge">Code Completion</span>
      <div className="exercise-question">{exercise.question}</div>
      
      {exercise.code_template && (
        <div className="code-template">{exercise.code_template}</div>
      )}

      <textarea
        className="textarea-input"
        value={code}
        onChange={(e) => setCode(e.target.value)}
        placeholder="Write your code here..."
        disabled={submitted}
      />

      {!submitted && (
        <button
          className="submit-button"
          onClick={handleSubmit}
          disabled={!code.trim()}
        >
          Submit Answer
        </button>
      )}

      {submitted && (
        <div className={`feedback ${result ? 'correct' : 'incorrect'}`}>
          {result ? (
            <>
              <CheckCircle size={20} style={{ display: 'inline', marginRight: '0.5rem' }} />
              Correct! Well done!
            </>
          ) : (
            <>
              <XCircle size={20} style={{ display: 'inline', marginRight: '0.5rem' }} />
              Incorrect. A correct answer is: <code style={{ background: '#f7fafc', padding: '0.25rem 0.5rem', borderRadius: '4px' }}>{exercise.correct_answer}</code>
            </>
          )}
        </div>
      )}
    </div>
  );
}

export default CodeCompletion;
