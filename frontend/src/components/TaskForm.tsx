import { useState, FormEvent } from 'react'
import { CreateTaskRequest } from '../types/Task'

/**
 * TaskForm Component
 * Students should write unit tests for:
 * - Form rendering
 * - Input changes
 * - Form submission
 * - Validation logic
 * - Reset functionality
 *
 * Students should write integration tests for:
 * - Form submission with API calls
 * - Error handling and display
 */

interface TaskFormProps {
  onSubmit: (task: CreateTaskRequest) => void
  isLoading?: boolean
}

export const TaskForm = ({ onSubmit, isLoading = false }: TaskFormProps) => {
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [priority, setPriority] = useState(5)
  const [dueDate, setDueDate] = useState('')
  const [errors, setErrors] = useState<string[]>([])

  const validateForm = (): boolean => {
    const newErrors: string[] = []

    if (!title.trim()) {
      newErrors.push('Title is required')
    }

    if (priority < 0 || priority > 10) {
      newErrors.push('Priority must be between 0 and 10')
    }

    setErrors(newErrors)
    return newErrors.length === 0
  }

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault()

    if (!validateForm()) {
      return
    }

    const task: CreateTaskRequest = {
      title: title.trim(),
      description: description.trim() || undefined,
      priority,
      dueDate: dueDate || undefined,
    }

    onSubmit(task)
    resetForm()
  }

  const resetForm = () => {
    setTitle('')
    setDescription('')
    setPriority(5)
    setDueDate('')
    setErrors([])
  }

  return (
    <form onSubmit={handleSubmit} className="task-form" data-testid="task-form">
      <h2>Create New Task</h2>

      {errors.length > 0 && (
        <div className="errors" data-testid="form-errors">
          {errors.map((error, index) => (
            <div key={index} className="error">
              {error}
            </div>
          ))}
        </div>
      )}

      <div className="form-group">
        <label htmlFor="title">Title *</label>
        <input
          id="title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          disabled={isLoading}
          data-testid="title-input"
          placeholder="Enter task title"
        />
      </div>

      <div className="form-group">
        <label htmlFor="description">Description</label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          disabled={isLoading}
          data-testid="description-input"
          placeholder="Enter task description"
          rows={4}
        />
      </div>

      <div className="form-group">
        <label htmlFor="priority">Priority (0-10)</label>
        <input
          id="priority"
          type="number"
          min="0"
          max="10"
          value={priority}
          onChange={(e) => setPriority(parseInt(e.target.value))}
          disabled={isLoading}
          data-testid="priority-input"
        />
      </div>

      <div className="form-group">
        <label htmlFor="dueDate">Due Date</label>
        <input
          id="dueDate"
          type="date"
          value={dueDate}
          onChange={(e) => setDueDate(e.target.value)}
          disabled={isLoading}
          data-testid="due-date-input"
        />
      </div>

      <div className="form-actions">
        <button
          type="submit"
          disabled={isLoading}
          className="btn btn-primary"
          data-testid="submit-button"
        >
          {isLoading ? 'Creating...' : 'Create Task'}
        </button>
        <button
          type="button"
          onClick={resetForm}
          disabled={isLoading}
          className="btn btn-secondary"
          data-testid="reset-button"
        >
          Reset
        </button>
      </div>
    </form>
  )
}
