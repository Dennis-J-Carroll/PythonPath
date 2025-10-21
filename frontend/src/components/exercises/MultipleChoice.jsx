import { useState } from 'react';
import { CheckCircle, XCircle } from 'lucide-react';

function MultipleChoice({ exercise, result, onComplete }) {
  const [selectedOption, setSelectedOption] = useState(null);
  const [submitted, setSubmitted] = useState(result !== undefined);

  const handleSubmit = () => {
    if (selectedOption === null) return;
    const isCorrect = selectedOption === exercise.correct_answer;
    setSubmitted(true);
    onComplete(isCorrect);
  };

  const getOptionClass = (option) => {
    if (!submitted) {
      return selectedOption === option ? 'selected' : '';
    }
    if (option === exercise.correct_answer) return 'correct';
    if (option === selectedOption && option !== exercise.correct_answer) return 'incorrect';
    return '';
  };

  return (
    <div className={`exercise-container ${submitted ? (result ? 'correct' : 'incorrect') : ''}`}>
      <span className="exercise-type-badge">Multiple Choice</span>
      <div className="exercise-question">{exercise.question}</div>
      
      <div className="options-grid">
        {exercise.options.map((option, index) => (
          <button
            key={index}
            className={`option-button ${getOptionClass(option)}`}
            onClick={() => !submitted && setSelectedOption(option)}
            disabled={submitted}
          >
            {option}
          </button>
        ))}
      </div>

      {!submitted && (
        <button
          className="submit-button"
          onClick={handleSubmit}
          disabled={selectedOption === null}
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

export default MultipleChoice;
