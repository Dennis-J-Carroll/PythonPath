import { useState } from 'react';
import './App.css';
import LessonsList from './components/LessonsList';
import LessonDetail from './components/LessonDetail';
import { Code2 } from 'lucide-react';

function App() {
  const [selectedLessonId, setSelectedLessonId] = useState(null);

  return (
    <div className="app">
      <header className="header">
        <h1>
          <Code2 size={32} style={{ display: 'inline', marginRight: '0.5rem', verticalAlign: 'middle' }} />
          Python Learning Platform
        </h1>
        <p>Master Python built-in functions with interactive lessons and exercises</p>
      </header>

      {selectedLessonId ? (
        <LessonDetail
          lessonId={selectedLessonId}
          onBack={() => setSelectedLessonId(null)}
        />
      ) : (
        <LessonsList onSelectLesson={setSelectedLessonId} />
      )}
    </div>
  );
}

export default App;
