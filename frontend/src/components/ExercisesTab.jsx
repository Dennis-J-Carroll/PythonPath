import MultipleChoice from './exercises/MultipleChoice';
import FillInBlank from './exercises/FillInBlank';
import MatchOutput from './exercises/MatchOutput';
import OrderSteps from './exercises/OrderSteps';
import CodeCompletion from './exercises/CodeCompletion';

function ExercisesTab({ exercises, exerciseResults, onExerciseComplete }) {
  const renderExercise = (exercise) => {
    const result = exerciseResults[exercise.id];

    switch (exercise.exercise_type) {
      case 'multiple_choice':
        return (
          <MultipleChoice
            exercise={exercise}
            result={result}
            onComplete={(isCorrect) => onExerciseComplete(exercise.id, isCorrect)}
          />
        );
      case 'fill_in_blank':
        return (
          <FillInBlank
            exercise={exercise}
            result={result}
            onComplete={(isCorrect) => onExerciseComplete(exercise.id, isCorrect)}
          />
        );
      case 'match_output':
        return (
          <MatchOutput
            exercise={exercise}
            result={result}
            onComplete={(isCorrect) => onExerciseComplete(exercise.id, isCorrect)}
          />
        );
      case 'order_steps':
        return (
          <OrderSteps
            exercise={exercise}
            result={result}
            onComplete={(isCorrect) => onExerciseComplete(exercise.id, isCorrect)}
          />
        );
      case 'code_completion':
        return (
          <CodeCompletion
            exercise={exercise}
            result={result}
            onComplete={(isCorrect) => onExerciseComplete(exercise.id, isCorrect)}
          />
        );
      default:
        return <div>Unknown exercise type</div>;
    }
  };

  const correctCount = Object.values(exerciseResults).filter(Boolean).length;
  const totalCompleted = Object.keys(exerciseResults).length;

  return (
    <div>
      <h3 style={{ color: '#2d3748', marginBottom: '1.5rem' }}>
        Practice Exercises
      </h3>
      
      {totalCompleted > 0 && (
        <div className="score-display">
          <h3>Your Progress</h3>
          <div className="score-stats">
            <div className="stat-item">
              <div className="stat-label">Completed</div>
              <div className="stat-value">{totalCompleted}/{exercises.length}</div>
            </div>
            <div className="stat-item">
              <div className="stat-label">Correct</div>
              <div className="stat-value">{correctCount}/{totalCompleted}</div>
            </div>
            <div className="stat-item">
              <div className="stat-label">Score</div>
              <div className="stat-value">
                {totalCompleted > 0 ? Math.round((correctCount / totalCompleted) * 100) : 0}%
              </div>
            </div>
          </div>
        </div>
      )}

      {exercises.map((exercise, index) => (
        <div key={exercise.id}>
          <h4 style={{ color: '#2d3748', marginTop: '2rem', marginBottom: '1rem', fontSize: '1.2rem' }}>
            Exercise {index + 1}
          </h4>
          {renderExercise(exercise)}
        </div>
      ))}
    </div>
  );
}

export default ExercisesTab;
