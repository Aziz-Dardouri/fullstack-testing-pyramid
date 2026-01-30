import { useState, useEffect } from 'react'
import { TaskList } from './components/TaskList'
import { TaskForm } from './components/TaskForm'
import { Task, CreateTaskRequest, TaskStatus } from './types/Task'
import {
  getAllTasks,
  createTask,
  deleteTask,
  completeTask,
  getTasksByStatus,
} from './services/taskService'

/**
 * Main App Component
 * Students should write integration tests for:
 * - Initial data loading
 * - Task creation flow
 * - Task deletion flow
 * - Task completion flow
 * - Filter functionality
 * - Error handling
 * - Loading states
 *
 * Students should write E2E tests for:
 * - Complete user workflows
 * - Navigation between different states
 * - Error scenarios
 */

function App() {
  const [tasks, setTasks] = useState<Task[]>([])
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [filter, setFilter] = useState<TaskStatus | 'ALL'>('ALL')

  useEffect(() => {
    loadTasks()
  }, [filter])

  const loadTasks = async () => {
    setIsLoading(true)
    setError(null)

    try {
      const data =
        filter === 'ALL'
          ? await getAllTasks()
          : await getTasksByStatus(filter)
      setTasks(data)
    } catch (err) {
      setError('Failed to load tasks. Please try again.')
      console.error('Error loading tasks:', err)
    } finally {
      setIsLoading(false)
    }
  }

  const handleCreateTask = async (taskData: CreateTaskRequest) => {
    setIsLoading(true)
    setError(null)

    try {
      await createTask(taskData)
      await loadTasks()
    } catch (err) {
      setError('Failed to create task. Please try again.')
      console.error('Error creating task:', err)
    } finally {
      setIsLoading(false)
    }
  }

  const handleDeleteTask = async (taskId: number) => {
    setIsLoading(true)
    setError(null)

    try {
      await deleteTask(taskId)
      await loadTasks()
    } catch (err) {
      setError('Failed to delete task. Please try again.')
      console.error('Error deleting task:', err)
    } finally {
      setIsLoading(false)
    }
  }

  const handleCompleteTask = async (taskId: number) => {
    setIsLoading(true)
    setError(null)

    try {
      await completeTask(taskId)
      await loadTasks()
    } catch (err) {
      setError('Failed to complete task. Please try again.')
      console.error('Error completing task:', err)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="app" data-testid="app">
      <header className="app-header">
        <h1>SQ DevOps Assignment - Task Manager</h1>
      </header>

      <main className="app-main">
        {error && (
          <div className="error-banner" data-testid="error-banner">
            {error}
          </div>
        )}

        <div className="content-grid">
          <section className="form-section">
            <TaskForm onSubmit={handleCreateTask} isLoading={isLoading} />
          </section>

          <section className="list-section">
            <div className="list-header">
              <h2>Tasks</h2>
              <div className="filter-controls" data-testid="filter-controls">
                <label htmlFor="status-filter">Filter by status:</label>
                <select
                  id="status-filter"
                  value={filter}
                  onChange={(e) => setFilter(e.target.value as TaskStatus | 'ALL')}
                  data-testid="status-filter"
                >
                  <option value="ALL">All</option>
                  <option value={TaskStatus.TODO}>To Do</option>
                  <option value={TaskStatus.IN_PROGRESS}>In Progress</option>
                  <option value={TaskStatus.COMPLETED}>Completed</option>
                </select>
              </div>
            </div>

            {isLoading && <div className="loading" data-testid="loading">Loading...</div>}

            {!isLoading && (
              <TaskList
                tasks={tasks}
                onDeleteClick={handleDeleteTask}
                onCompleteClick={handleCompleteTask}
              />
            )}
          </section>
        </div>
      </main>
    </div>
  )
}

export default App
