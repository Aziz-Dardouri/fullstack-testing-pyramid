package com.sqdevops.controller

import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import com.sqdevops.service.TaskService
import com.sqdevops.service.TaskNotFoundException
import com.sqdevops.service.InvalidTaskException
import org.springframework.http.HttpStatus
import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.*

/**
 * REST Controller for Task operations.
 * Students should write integration tests for:
 * - All API endpoints
 * - Request/response validation
 * - Error handling
 * - HTTP status codes
 */
@RestController
@RequestMapping("/api/tasks")
@CrossOrigin(origins = ["http://localhost:3000"])
class TaskController(
    private val taskService: TaskService
) {

    /**
     * GET /api/tasks - Get all tasks
     * TODO: Students should write integration tests
     */
    @GetMapping
    fun getAllTasks(): ResponseEntity<List<Task>> {
        val tasks = taskService.getAllTasks()
        return ResponseEntity.ok(tasks)
    }

    /**
     * GET /api/tasks/{id} - Get task by ID
     * TODO: Students should write integration tests for success and 404 cases
     */
    @GetMapping("/{id}")
    fun getTaskById(@PathVariable id: Long): ResponseEntity<Task> {
        val task = taskService.getTaskById(id)
        return ResponseEntity.ok(task)
    }

    /**
     * POST /api/tasks - Create a new task
     * TODO: Students should write integration tests for creation and validation errors
     */
    @PostMapping
    fun createTask(@RequestBody task: Task): ResponseEntity<Task> {
        val createdTask = taskService.createTask(task)
        return ResponseEntity.status(HttpStatus.CREATED).body(createdTask)
    }

    /**
     * PUT /api/tasks/{id} - Update a task
     * TODO: Students should write integration tests
     */
    @PutMapping("/{id}")
    fun updateTask(
        @PathVariable id: Long,
        @RequestBody task: Task
    ): ResponseEntity<Task> {
        val updatedTask = taskService.updateTask(id, task)
        return ResponseEntity.ok(updatedTask)
    }

    /**
     * DELETE /api/tasks/{id} - Delete a task
     * TODO: Students should write integration tests
     */
    @DeleteMapping("/{id}")
    fun deleteTask(@PathVariable id: Long): ResponseEntity<Void> {
        taskService.deleteTask(id)
        return ResponseEntity.noContent().build()
    }

    /**
     * GET /api/tasks/status/{status} - Get tasks by status
     * TODO: Students should write integration tests
     */
    @GetMapping("/status/{status}")
    fun getTasksByStatus(@PathVariable status: TaskStatus): ResponseEntity<List<Task>> {
        val tasks = taskService.getTasksByStatus(status)
        return ResponseEntity.ok(tasks)
    }

    /**
     * GET /api/tasks/high-priority - Get high priority tasks
     * TODO: Students should write integration tests
     */
    @GetMapping("/high-priority")
    fun getHighPriorityTasks(): ResponseEntity<List<Task>> {
        val tasks = taskService.getHighPriorityTasks()
        return ResponseEntity.ok(tasks)
    }

    /**
     * GET /api/tasks/overdue - Get overdue tasks
     * TODO: Students should write integration tests
     */
    @GetMapping("/overdue")
    fun getOverdueTasks(): ResponseEntity<List<Task>> {
        val tasks = taskService.getOverdueTasks()
        return ResponseEntity.ok(tasks)
    }

    /**
     * POST /api/tasks/{id}/complete - Mark task as complete
     * TODO: Students should write integration tests
     */
    @PostMapping("/{id}/complete")
    fun completeTask(@PathVariable id: Long): ResponseEntity<Task> {
        val task = taskService.completeTask(id)
        return ResponseEntity.ok(task)
    }

    /**
     * Exception handler for TaskNotFoundException
     * TODO: Students should write integration tests for error responses
     */
    @ExceptionHandler(TaskNotFoundException::class)
    fun handleTaskNotFound(ex: TaskNotFoundException): ResponseEntity<ErrorResponse> {
        val errorResponse = ErrorResponse(
            message = ex.message ?: "Task not found",
            status = HttpStatus.NOT_FOUND.value()
        )
        return ResponseEntity.status(HttpStatus.NOT_FOUND).body(errorResponse)
    }

    /**
     * Exception handler for InvalidTaskException
     * TODO: Students should write integration tests for validation errors
     */
    @ExceptionHandler(InvalidTaskException::class)
    fun handleInvalidTask(ex: InvalidTaskException): ResponseEntity<ErrorResponse> {
        val errorResponse = ErrorResponse(
            message = ex.message ?: "Invalid task",
            status = HttpStatus.BAD_REQUEST.value()
        )
        return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(errorResponse)
    }
}

data class ErrorResponse(
    val message: String,
    val status: Int
)
