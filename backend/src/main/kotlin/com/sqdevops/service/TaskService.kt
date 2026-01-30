package com.sqdevops.service

import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import com.sqdevops.repository.TaskRepository
import org.springframework.stereotype.Service
import org.springframework.transaction.annotation.Transactional
import java.time.LocalDateTime

/**
 * Service layer for Task operations.
 * Students should write unit tests for:
 * - Business logic
 * - Error handling
 * - Edge cases
 *
 * Students should write integration tests for:
 * - Service + Repository interaction
 * - Transaction management
 * - Data persistence
 */
@Service
class TaskService(
    private val taskRepository: TaskRepository
) {

    /**
     * Get all tasks
     * TODO: Students should write unit tests (mocking repository)
     * TODO: Students should write integration tests (real database)
     */
    fun getAllTasks(): List<Task> {
        return taskRepository.findAll()
    }

    /**
     * Get task by ID
     * TODO: Students should write unit tests for both success and not-found cases
     */
    fun getTaskById(id: Long): Task {
        return taskRepository.findById(id)
            .orElseThrow { TaskNotFoundException("Task not found with id: $id") }
    }

    /**
     * Create a new task
     * TODO: Students should write unit tests for validation
     * TODO: Students should write integration tests for persistence
     */
    @Transactional
    fun createTask(task: Task): Task {
        validateTask(task)
        return taskRepository.save(task)
    }

    /**
     * Update an existing task
     * TODO: Students should write unit tests for all update scenarios
     * TODO: Students should write integration tests
     */
    @Transactional
    fun updateTask(id: Long, updatedTask: Task): Task {
        val existingTask = getTaskById(id)

        existingTask.title = updatedTask.title
        existingTask.description = updatedTask.description
        existingTask.status = updatedTask.status
        existingTask.priority = updatedTask.priority
        existingTask.dueDate = updatedTask.dueDate
        existingTask.updatedAt = LocalDateTime.now()

        return taskRepository.save(existingTask)
    }

    /**
     * Delete a task
     * TODO: Students should write unit tests
     * TODO: Students should write integration tests to verify deletion
     */
    @Transactional
    fun deleteTask(id: Long) {
        val task = getTaskById(id)
        taskRepository.delete(task)
    }

    /**
     * Get tasks by status
     * TODO: Students should write unit tests
     */
    fun getTasksByStatus(status: TaskStatus): List<Task> {
        return taskRepository.findByStatus(status)
    }

    /**
     * Get high priority tasks
     * TODO: Students should write unit tests
     */
    fun getHighPriorityTasks(): List<Task> {
        return taskRepository.findByPriorityGreaterThanEqual(8)
    }

    /**
     * Get overdue tasks
     * TODO: Students should write unit tests with mocked time
     * TODO: Students should write integration tests
     */
    fun getOverdueTasks(): List<Task> {
        return taskRepository.findOverdueTasks()
    }

    /**
     * Complete a task
     * TODO: Students should write unit tests for state transition
     * TODO: Students should write integration tests
     */
    @Transactional
    fun completeTask(id: Long): Task {
        val task = getTaskById(id)
        task.complete()
        return taskRepository.save(task)
    }

    /**
     * Validate task
     * TODO: Students should write unit tests for all validation rules
     */
    private fun validateTask(task: Task) {
        if (task.title.isBlank()) {
            throw InvalidTaskException("Task title cannot be blank")
        }
        if (task.priority !in 0..10) {
            throw InvalidTaskException("Task priority must be between 0 and 10")
        }
    }
}

class TaskNotFoundException(message: String) : RuntimeException(message)
class InvalidTaskException(message: String) : RuntimeException(message)
