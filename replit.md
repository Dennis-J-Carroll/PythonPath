# Python Learning Platform

## Overview
An interactive full-stack web application designed to teach Python built-in functions through engaging lessons and exercises. The platform features a FastAPI backend with SQLite database and a React frontend with Vite.

## Project Structure

### Backend (`/backend`)
- **Framework**: FastAPI with SQLAlchemy ORM
- **Database**: SQLite with auto-seeding
- **Models**: Lesson, Exercise, UserProgress
- **API Endpoints**:
  - `GET /lessons` - List all lessons
  - `GET /lessons/{id}` - Get specific lesson with exercises
  - `POST /progress` - Track user completion
  - `GET /progress/{user_id}` - Get user progress

### Frontend (`/frontend`)
- **Framework**: React 18 with Vite
- **Features**:
  - Three-tab learning interface (Theory, Breakdown, Exercises)
  - Five exercise types: Multiple choice, Fill in blank, Match output, Order steps, Code completion
  - Progress tracking with visual indicators
  - Responsive design with custom CSS

## Current State

### Lessons Implemented (10 Functions)
1. **len()** - Understanding sequence length
2. **sum()** - Adding numeric sequences
3. **max()** - Finding largest elements
4. **min()** - Finding smallest elements
5. **range()** - Generating number sequences
6. **abs()** - Getting absolute values
7. **all()** - Testing if all elements are true
8. **any()** - Testing if any element is true
9. **sorted()** - Sorting sequences
10. **zip()** - Combining multiple iterables

Each lesson includes:
- Theory explanation
- Complexity analysis
- Step-by-step implementation breakdown
- 5 interactive exercises (one of each type)

## Architecture

### Data Flow
1. User selects a lesson from the grid
2. Lesson data fetched from FastAPI backend
3. Three tabs display: Theory, Breakdown, Exercises
4. User completes exercises, which are validated client-side
5. Progress saved to backend via API
6. Visual progress indicators update in real-time

### Exercise Types
- **Multiple Choice**: Select correct answer from options
- **Fill in the Blank**: Complete missing code parts
- **Match Output**: Predict function output
- **Order the Steps**: Arrange implementation steps correctly
- **Code Completion**: Write code snippets

## Technical Details

### Backend Stack
- FastAPI for REST API
- SQLAlchemy for ORM
- Pydantic for data validation
- SQLite for database
- Auto-seeding on startup

### Frontend Stack
- React 18 with hooks
- Axios for API calls
- Lucide React for icons
- Custom CSS (no framework)
- Drag-and-drop for ordering exercises

## Development

### Running the Application
1. **Backend**: `uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload`
2. **Frontend**: `cd frontend && npm run dev`

The frontend runs on port 5000 and connects to the backend API on port 8000.

## Recent Changes
- Initial project setup with full-stack implementation
- Created all 5 lesson modules with comprehensive content
- Implemented all 5 exercise types as modular React components
- Added progress tracking system
- Configured CORS for cross-origin requests
- Set up Vite with proper host configuration for Replit environment

## User Preferences
None specified yet.
