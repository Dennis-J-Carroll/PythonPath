function BreakdownTab({ lesson }) {
  return (
    <div>
      <h3 style={{ color: '#2d3748', marginBottom: '1.5rem' }}>
        How {lesson.function_name} Works Internally
      </h3>
      <ul className="steps-list">
        {lesson.implementation_steps.map((step, index) => (
          <li key={index}>{step}</li>
        ))}
      </ul>
    </div>
  );
}

export default BreakdownTab;
