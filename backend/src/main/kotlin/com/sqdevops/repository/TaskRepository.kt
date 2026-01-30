package com.sqdevops.repository

import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import org.springframework.data.jpa.repository.JpaRepository
import org.springframework.data.jpa.repository.Query
import org.springframework.stereotype.Repository
import java.time.LocalDateTime

/**
 * Repository for Task entity.
 * Students should write integration tests for:
 * - CRUD operations
 * - Custom query methods
 * - Data integrity
 */
@Repository
interface TaskRepository : JpaRepository<Task, Long> {

    /**
     * Find tasks by status
     * TODO: Students should write integration tests
     */
    fun findByStatus(status: TaskStatus): List<Task>

    /**
     * Find tasks by priority greater than or equal to
     * TODO: Students should write integration tests
     */
    fun findByPriorityGreaterThanEqual(priority: Int): List<Task>

    /**
     * Find overdue tasks
     * TODO: Students should write integration tests
     */
    @Query("SELECT t FROM Task t WHERE t.dueDate < :now AND t.status != 'COMPLETED'")
    fun findOverdueTasks(now: LocalDateTime = LocalDateTime.now()): List<Task>

    /**
     * Find tasks due within the next N days
     * TODO: Students should write integration tests
     */
    @Query("SELECT t FROM Task t WHERE t.dueDate BETWEEN :start AND :end")
    fun findTasksDueBetween(start: LocalDateTime, end: LocalDateTime): List<Task>
}
