import { useState } from 'react';
import { CheckCircle, XCircle } from 'lucide-react';

function FillInBlank({ exercise, result, onComplete }) {
  const [answer, setAnswer] = useState('');
  const [submitted, setSubmitted] = useState(result !== undefined);

  const handleSubmit = () => {
    if (!answer.trim()) return;
    const isCorrect = answer.trim().toLowerCase() === exercise.correct_answer.toLowerCase();
    setSubmitted(true);
    onComplete(isCorrect);
  };

  return (
    <div className={`exercise-container ${submitted ? (result ? 'correct' : 'incorrect') : ''}`}>
      <span className="exercise-type-badge">Fill in the Blank</span>
      <div className="exercise-question">{exercise.question}</div>
      
      {exercise.code_template && (
        <div className="code-template">{exercise.code_template}</div>
      )}

      <input
        type="text"
        className="text-input"
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
        placeholder="Type your answer here..."
        disabled={submitted}
        onKeyPress={(e) => e.key === 'Enter' && !submitted && handleSubmit()}
      />

      {!submitted && (
        <button
          className="submit-button"
          onClick={handleSubmit}
          disabled={!answer.trim()}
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
              Incorrect. The correct answer is: {exercise.correct_answer}
            </>
          )}
        </div>
      )}
    </div>
  );
}

export default FillInBlank;
