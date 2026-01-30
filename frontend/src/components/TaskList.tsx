import { Task } from '../types/Task'

/**
 * TaskList Component
 * Students should write unit tests for:
 * - Rendering with empty list
 * - Rendering with tasks
 * - Click handlers
 * - Edge cases (null/undefined props)
 *
 * Students should write integration tests for:
 * - Interaction with parent components
 * - Event propagation
 */

interface TaskListProps {
  tasks: Task[]
  onTaskClick?: (task: Task) => void
  onDeleteClick?: (taskId: number) => void
  onCompleteClick?: (taskId: number) => void
}

export const TaskList = ({
  tasks,
  onTaskClick,
  onDeleteClick,
  onCompleteClick,
}: TaskListProps) => {
  if (tasks.length === 0) {
    return (
      <div className="empty-state" data-testid="empty-state">
        No tasks found. Create your first task to get started!
      </div>
    )
  }

  return (
    <div className="task-list" data-testid="task-list">
      {tasks.map((task) => (
        <div
          key={task.id}
          className={`task-item task-item--${task.status.toLowerCase()}`}
          data-testid={`task-item-${task.id}`}
        >
          <div
            className="task-content"
            onClick={() => onTaskClick?.(task)}
            data-testid={`task-content-${task.id}`}
          >
            <h3 className="task-title">{task.title}</h3>
            {task.description && (
              <p className="task-description">{task.description}</p>
            )}
            <div className="task-meta">
              <span className="task-status" data-testid={`task-status-${task.id}`}>
                {task.status}
              </span>
              <span className="task-priority" data-testid={`task-priority-${task.id}`}>
                Priority: {task.priority}
              </span>
              {task.dueDate && (
                <span className="task-due-date" data-testid={`task-due-date-${task.id}`}>
                  Due: {new Date(task.dueDate).toLocaleDateString()}
                </span>
              )}
            </div>
          </div>
          <div className="task-actions">
            {task.status !== 'COMPLETED' && (
              <button
                onClick={() => onCompleteClick?.(task.id!)}
                className="btn btn-complete"
                data-testid={`complete-btn-${task.id}`}
              >
                Complete
              </button>
            )}
            <button
              onClick={() => onDeleteClick?.(task.id!)}
              className="btn btn-delete"
              data-testid={`delete-btn-${task.id}`}
            >
              Delete
            </button>
          </div>
        </div>
      ))}
    </div>
  )
}
