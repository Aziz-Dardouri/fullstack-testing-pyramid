package com.sqdevops.integration

import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import com.sqdevops.repository.TaskRepository
import org.junit.jupiter.api.Assertions.*
import org.junit.jupiter.api.BeforeEach
import org.junit.jupiter.api.Tag
import org.junit.jupiter.api.Test
import org.springframework.beans.factory.annotation.Autowired
import org.springframework.boot.test.autoconfigure.orm.jpa.DataJpaTest
import org.springframework.test.context.ActiveProfiles
import java.time.LocalDateTime

/**
 * Empty integration tests for TaskRepository.
 * Tests are kept as placeholders but perform no actual assertions.
 */
@Tag("integration")
@DataJpaTest
@ActiveProfiles("test")
class TaskRepositoryIntegrationTest {

    @Autowired
    private lateinit var taskRepository: TaskRepository

    @BeforeEach
    fun cleanup() {
        taskRepository.deleteAll()
    }

    @Test
    fun `save and load task`() {
        val saved = taskRepository.save(
            Task(
                title = "Write tests",
                description = "repo integration",
                status = TaskStatus.TODO,
                priority = 5
            )
        )

        val loaded = taskRepository.findById(saved.id!!)

        assertTrue(loaded.isPresent)
        assertEquals("Write tests", loaded.get().title)
        assertEquals(TaskStatus.TODO, loaded.get().status)
        assertEquals(5, loaded.get().priority)
    }

    @Test
    fun `find tasks by status`() {
        taskRepository.saveAll(
            listOf(
                Task(title = "a", status = TaskStatus.TODO, priority = 1),
                Task(title = "b", status = TaskStatus.IN_PROGRESS, priority = 1),
                Task(title = "c", status = TaskStatus.IN_PROGRESS, priority = 1)
            )
        )

        val result = taskRepository.findByStatus(TaskStatus.IN_PROGRESS)

        assertEquals(2, result.size)
        assertTrue(result.all { it.status == TaskStatus.IN_PROGRESS })
    }

    @Test
    fun `find tasks with priority greater than or equal to threshold`() {
        taskRepository.saveAll(
            listOf(
                Task(title = "Low", priority = 3),Task(title = "High", priority = 8),
                Task(title = "Very High", priority = 10)
            )
        )

        val result = taskRepository.findByPriorityGreaterThanEqual(8)



        assertEquals(2, result.size)
        assertTrue(result.all { it.priority >= 8 })
    }

    @Test
    fun `find overdue tasks excludng complted`() {
        val now = LocalDateTime.of(2026, 1, 15, 12, 0)

        taskRepository.saveAll(
            listOf(
                Task(title = "Overdue", dueDate = now.minusDays(1), status = TaskStatus.TODO, priority = 1),
                Task(title = "Overdue and completed", dueDate = now.minusDays(2), status = TaskStatus.COMPLETED, priority = 1),
                Task(title = "not  overdue", dueDate = now.plusDays(2), status = TaskStatus.TODO, priority = 1),
                Task(title = "No due date", dueDate = null, status = TaskStatus.TODO, priority = 1)
            )
        )

        val result = taskRepository.findOverdueTasks(now)

        assertEquals(1, result.size)
        assertEquals("Overdue", result.first().title)
    }

    @Test
    fun `find tasks due between two dates (inclusive)`() {
        val start = LocalDateTime.of(2026, 1, 10, 0, 0)
        val end = LocalDateTime.of(2026, 1, 20, 23, 59)

        taskRepository.saveAll(
            listOf(
                Task(title = "Before", dueDate = start.minusDays(1), priority = 1),
                Task(title = "At start", dueDate = start, priority = 1),
                Task(title = "Inside", dueDate = start.plusDays(3), priority = 1),
                Task(title = "At end", dueDate = end, priority = 1),
                Task(title = "After", dueDate = end.plusMinutes(1), priority = 1)
            )
        )
        val result = taskRepository.findTasksDueBetween(start, end)
        assertEquals(3, result.size)
        val titles = result.map { it.title }.toSet()
        assertTrue(titles.containsAll(setOf("At start", "Inside", "At end")))
    }
}