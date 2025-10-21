import { useState, useEffect } from 'react';
import { lessonsAPI } from '../services/api';
import { BookOpen } from 'lucide-react';

function LessonsList({ onSelectLesson }) {
  const [lessons, setLessons] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchLessons = async () => {
      try {
        const response = await lessonsAPI.getAll();
        setLessons(response.data);
        setLoading(false);
      } catch (err) {
        setError('Failed to load lessons. Please try again.');
        setLoading(false);
      }
    };

    fetchLessons();
  }, []);

  if (loading) {
    return <div className="loading">Loading lessons...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  return (
    <div className="container">
      <h2 style={{ fontSize: '1.5rem', marginBottom: '0.5rem', color: '#2d3748' }}>
        Available Lessons
      </h2>
      <p style={{ color: '#718096', marginBottom: '1rem' }}>
        Choose a Python built-in function to learn
      </p>
      <div className="lessons-grid">
        {lessons.map((lesson) => (
          <div
            key={lesson.id}
            className="lesson-card"
            onClick={() => onSelectLesson(lesson.id)}
          >
            <h3>
              <BookOpen size={24} color="#667eea" />
              {lesson.title}
            </h3>
            <span className="function-name">{lesson.function_name}</span>
            <p>{lesson.description}</p>
            <span className="complexity-badge">{lesson.complexity}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

export default LessonsList;
