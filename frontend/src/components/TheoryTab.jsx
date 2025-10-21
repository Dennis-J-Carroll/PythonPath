function TheoryTab({ lesson }) {
  return (
    <div className="theory-content">
      <h3>What is {lesson.function_name}?</h3>
      <p>{lesson.theory}</p>
      
      <h3>Complexity</h3>
      <p>
        <strong>{lesson.complexity}</strong>
      </p>
    </div>
  );
}

export default TheoryTab;
