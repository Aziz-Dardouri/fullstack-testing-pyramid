package com.sqdevops.unit

import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import org.junit.jupiter.api.Tag
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.Assertions.*
import java.time.LocalDateTime

/**
 * Empty unit tests for the Task entity.
 * Tests are kept as placeholders but perform no actual assertions.
 */
@Tag("unit")
class TaskTest {

    @Test
    fun `new task should have default  status todo and priority 0`() {
        val task = Task(title = " new Task ")

        assertEquals(TaskStatus.TODO, task.status)
        assertEquals(0, task.priority)
        assertNotNull(task.createdAt)
        assertNull(task.updatedAt)
        assertNull(task.dueDate)
    }

    @Test
    fun `isOverdue should return true when due date is in the past and status is not completed`() {
        val pastDate = LocalDateTime.now().minusDays(1)
        val task = Task(title = "late Task", dueDate = pastDate, status = TaskStatus.TODO)

        assertTrue(task.isOverdue(), "Task should be overdue")
    }

    @Test
    fun `isOverdue should return false when duedate is in the future`() {
        val futureDate = LocalDateTime.now().plusDays(1)
        val task = Task(title = "future Task", dueDate = futureDate, status = TaskStatus.TODO)
        assertFalse(task.isOverdue(), "Task should not be overdue yet")
    }


    @Test
    fun `isOverdue should return false when task is completed even if due date passed`() {
        val pastDate = LocalDateTime.now().minusDays(1)
        val task = Task(
            title = "Done Task",
            dueDate = pastDate,
            status = TaskStatus.COMPLETED
        )
        assertFalse(task.isOverdue(), "Completed tasks should never be overdue")
    }

    @Test
    fun `complete should update status to COMPLETED and set updatedAt`() {
        val task = Task(title = "Task to Complete")
        

        assertNull(task.updatedAt)
        assertNotEquals(TaskStatus.COMPLETED, task.status)
        task.complete()
        assertEquals(TaskStatus.COMPLETED, task.status)
        assertNotNull(task.updatedAt, "updatedAt should be set after completion")
        
        val now = LocalDateTime.now()
        assertTrue(task.updatedAt!!.isBefore(now.plusSeconds(1)))
        assertTrue(task.updatedAt!!.isAfter(now.minusSeconds(1)))
    }

    @Test
    fun `isHighPriority should return false for priority below 8`() {
        val task = Task(title = "Low Priority", priority = 5)
        assertFalse(task.isHighPriority())
    }


    @Test
    fun `isHighPriority should return true for priority above 8`() {
        val task = Task(title = "Critical Priority", priority = 10)
        assertTrue(task.isHighPriority())
    }

}