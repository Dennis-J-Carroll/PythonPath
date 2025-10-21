import { useState } from 'react';
import { CheckCircle, XCircle, GripVertical } from 'lucide-react';

function OrderSteps({ exercise, result, onComplete }) {
  const [items, setItems] = useState(() => {
    const shuffled = [...exercise.options];
    for (let i = shuffled.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
  });
  const [submitted, setSubmitted] = useState(result !== undefined);
  const [draggedIndex, setDraggedIndex] = useState(null);

  const handleDragStart = (index) => {
    setDraggedIndex(index);
  };

  const handleDragOver = (e, index) => {
    e.preventDefault();
    if (draggedIndex === null || draggedIndex === index) return;

    const newItems = [...items];
    const draggedItem = newItems[draggedIndex];
    newItems.splice(draggedIndex, 1);
    newItems.splice(index, 0, draggedItem);
    
    setItems(newItems);
    setDraggedIndex(index);
  };

  const handleDragEnd = () => {
    setDraggedIndex(null);
  };

  const handleSubmit = () => {
    const correctOrder = JSON.parse(exercise.correct_answer);
    const isCorrect = JSON.stringify(items) === JSON.stringify(correctOrder);
    setSubmitted(true);
    onComplete(isCorrect);
  };

  return (
    <div className={`exercise-container ${submitted ? (result ? 'correct' : 'incorrect') : ''}`}>
      <span className="exercise-type-badge">Order the Steps</span>
      <div className="exercise-question">{exercise.question}</div>
      
      <div className="draggable-items">
        {items.map((item, index) => (
          <div
            key={index}
            className={`draggable-item ${draggedIndex === index ? 'dragging' : ''}`}
            draggable={!submitted}
            onDragStart={() => handleDragStart(index)}
            onDragOver={(e) => handleDragOver(e, index)}
            onDragEnd={handleDragEnd}
          >
            <GripVertical size={20} className="drag-handle" />
            <span>{item}</span>
          </div>
        ))}
      </div>

      {!submitted && (
        <button
          className="submit-button"
          onClick={handleSubmit}
          style={{ marginTop: '1rem' }}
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
              Incorrect. Try reviewing the breakdown section to understand the correct order.
            </>
          )}
        </div>
      )}
    </div>
  );
}

export default OrderSteps;
