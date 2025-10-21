import { useState, useEffect } from 'react';
import { lessonsAPI, progressAPI } from '../services/api';
import { ArrowLeft } from 'lucide-react';
import TheoryTab from './TheoryTab';
import BreakdownTab from './BreakdownTab';
import ExercisesTab from './ExercisesTab';

function LessonDetail({ lessonId, onBack }) {
  const [lesson, setLesson] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('theory');
  const [exerciseResults, setExerciseResults] = useState({});

  useEffect(() => {
    const fetchLesson = async () => {
      try {
        const response = await lessonsAPI.getById(lessonId);
        setLesson(response.data);
        setLoading(false);
      } catch (err) {
        setError('Failed to load lesson. Please try again.');
        setLoading(false);
      }
    };

    fetchLesson();
  }, [lessonId]);

  const handleExerciseComplete = (exerciseId, isCorrect) => {
    setExerciseResults((prev) => ({
      ...prev,
      [exerciseId]: isCorrect,
    }));
  };

  const calculateProgress = () => {
    const total = lesson?.exercises?.length || 0;
    const completed = Object.keys(exerciseResults).length;
    const correct = Object.values(exerciseResults).filter(Boolean).length;
    
    return {
      total,
      completed,
      correct,
      percentage: total > 0 ? (completed / total) * 100 : 0,
      score: total > 0 ? (correct / total) * 100 : 0,
    };
  };

  const saveProgress = async () => {
    const progress = calculateProgress();
    try {
      await progressAPI.create({
        user_id: 'default_user',
        lesson_id: lessonId,
        completed: progress.completed === progress.total,
        score: progress.score,
      });
    } catch (err) {
      console.error('Failed to save progress:', err);
    }
  };

  useEffect(() => {
    if (Object.keys(exerciseResults).length > 0) {
      saveProgress();
    }
  }, [exerciseResults]);

  if (loading) {
    return <div className="loading">Loading lesson...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (!lesson) {
    return <div className="error">Lesson not found.</div>;
  }

  const progress = calculateProgress();

  return (
    <div className="container">
      <div className="lesson-detail">
        <div className="lesson-header">
          <button className="back-button" onClick={onBack}>
            <ArrowLeft size={18} />
            Back to Lessons
          </button>
          <h2>{lesson.title}</h2>
          <p>{lesson.description}</p>
          <div style={{ marginTop: '1rem' }}>
            <span className="function-name" style={{ fontSize: '1.1rem', padding: '0.5rem 1rem' }}>
              {lesson.function_name}
            </span>
          </div>
          {progress.completed > 0 && (
            <div className="progress-bar">
              <div
                className="progress-fill"
                style={{ width: `${progress.percentage}%` }}
              />
            </div>
          )}
        </div>

        <div className="tabs">
          <button
            className={`tab ${activeTab === 'theory' ? 'active' : ''}`}
            onClick={() => setActiveTab('theory')}
          >
            Theory
          </button>
          <button
            className={`tab ${activeTab === 'breakdown' ? 'active' : ''}`}
            onClick={() => setActiveTab('breakdown')}
          >
            Breakdown
          </button>
          <button
            className={`tab ${activeTab === 'exercises' ? 'active' : ''}`}
            onClick={() => setActiveTab('exercises')}
          >
            Exercises ({progress.completed}/{progress.total})
          </button>
        </div>

        <div className="tab-content">
          {activeTab === 'theory' && <TheoryTab lesson={lesson} />}
          {activeTab === 'breakdown' && <BreakdownTab lesson={lesson} />}
          {activeTab === 'exercises' && (
            <ExercisesTab
              exercises={lesson.exercises}
              exerciseResults={exerciseResults}
              onExerciseComplete={handleExerciseComplete}
            />
          )}
        </div>
      </div>
    </div>
  );
}

export default LessonDetail;
