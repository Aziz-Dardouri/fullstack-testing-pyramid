package com.sqdevops.unit

import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import com.sqdevops.repository.TaskRepository
import com.sqdevops.service.TaskService
import com.sqdevops.service.TaskNotFoundException
import com.sqdevops.service.InvalidTaskException
import org.junit.jupiter.api.Tag
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.BeforeEach
import org.junit.jupiter.api.Assertions.*
import org.junit.jupiter.api.assertThrows
import org.mockito.Mockito.never 
import org.mockito.InjectMocks
import org.mockito.Mock
import org.mockito.MockitoAnnotations
import org.mockito.kotlin.whenever
import org.mockito.kotlin.verify
import org.mockito.kotlin.any
import org.mockito.kotlin.check   
import java.util.Optional
import java.time.LocalDateTime  

/**
 * Empty unit tests for TaskService.
 * Tests are kept as placeholders but perform no actual assertions.
 */
@Tag("unit")
class TaskServiceTest {

    @Mock
    private lateinit var taskRepository: TaskRepository

    @InjectMocks
    private lateinit var taskService: TaskService

    @BeforeEach
    fun setup() {
        MockitoAnnotations.openMocks(this)
    }
    private fun createTask(
        id: Long? = null,
        title: String = "Test Task",
        priority: Int = 0,
        status: TaskStatus = TaskStatus.TODO
    ): Task {
        return Task(
            id = id,
            title = title,
            description = null,
            status = status,
            priority = priority,
            createdAt = LocalDateTime.now(),
            updatedAt = null,
            dueDate = null
        )
    }
    
    @Test
    fun `getAllTasks should return the list of tasks`() {
        val tasks = listOf(createTask(id = 1L), createTask(id = 2L))
        whenever(taskRepository.findAll()).thenReturn(tasks)
        val result = taskService.getAllTasks()
        assertEquals(2, result.size)
        verify(taskRepository).findAll()
    }

    @Test
    fun `getTaskById should return task when found`() {
        val task = createTask(id = 1L)
        whenever(taskRepository.findById(1L)).thenReturn(Optional.of(task))
        val result = taskService.getTaskById(1L)


        assertNotNull(result)
        assertEquals(1L, result.id)
    }

    @Test
    fun `getTaskById should throw exception when not found`() {
        whenever(taskRepository.findById(99L)).thenReturn(Optional.empty())
        val exception = assertThrows<TaskNotFoundException> {
            taskService.getTaskById(99L)
        }
        assertEquals("Task not found with id: 99", exception.message)
    }

    @Test
    fun `createTask should save and return valid task`() {
        val taskInput = createTask(id = null, title = "New Task", priority = 5)
        val taskSaved = taskInput.copy(id = 1L)
        whenever(taskRepository.save(any<Task>())).thenReturn(taskSaved)

        val result = taskService.createTask(taskInput)

        assertNotNull(result)
        assertEquals(1L, result.id)
        assertEquals("New Task", result.title)
        verify(taskRepository).save(taskInput)
    }

    @Test
    fun `createTask should throw exception when title is emty`() {
        val invalidTask = createTask(id = null, title = "   ")

        val exception = assertThrows<InvalidTaskException> {
            taskService.createTask(invalidTask)

        }

        assertEquals("Task title cannot be blank", exception.message)
        verify(taskRepository, never()).save(any())
    }

    @Test
    fun `createTask should throw exception when priority is out of range`() {
        val invalidTask = createTask(id = null, priority = 11)

        val exception = assertThrows<InvalidTaskException> {
            taskService.createTask(invalidTask)
        }
        assertEquals("Task priority must be between 0 and 10", exception.message)
        verify(taskRepository, never()).save(any())
    }

    @Test
    fun `updateTask should update fields and save`() {
        val existingTask = createTask(id = 1L, title = "Old Title", priority = 1)
        val updateRequest = createTask(id = 1L, title = "Updated Title", priority = 10)
        
        whenever(taskRepository.findById(1L)).thenReturn(Optional.of(existingTask))
        whenever(taskRepository.save(any<Task>())).thenAnswer { it.arguments[0] as Task }
        val result = taskService.updateTask(1L, updateRequest)

        assertEquals("Updated Title", result.title)
        assertEquals(10, result.priority)
        assertNotNull(result.updatedAt)
        verify(taskRepository).save(existingTask)
    }

    @Test
    fun `deleteTask should delete existing task`() {
        val task = createTask(id = 1L)
        whenever(taskRepository.findById(1L)).thenReturn(Optional.of(task))

        taskService.deleteTask(1L)

        verify(taskRepository).delete(task)
    }

    @Test
    fun `completeTask should change status to COMPLETED and save`() {
        val task = createTask(id = 1L, status = TaskStatus.TODO)
        
        whenever(taskRepository.findById(1L)).thenReturn(Optional.of(task))
        whenever(taskRepository.save(any<Task>())).thenReturn(task)

        taskService.completeTask(1L)

        verify(taskRepository).save(check {
            assertEquals(TaskStatus.COMPLETED, it.status)
            assertNotNull(it.updatedAt)
        })
    }

    @Test
    fun `getHighPriorityTasks should call repository with correct condition  `() {
        taskService.getHighPriorityTasks()

        verify(taskRepository).findByPriorityGreaterThanEqual(8)
    }

    @Test
    fun `getTasksByStatus should call repository with correct status`() {
        taskService.getTasksByStatus(TaskStatus.IN_PROGRESS)

        verify(taskRepository).findByStatus(TaskStatus.IN_PROGRESS)
    }
    
    @Test
    fun `getOverdueTasks should call repository findOverdueTasks`() {
        taskService.getOverdueTasks()

        verify(taskRepository).findOverdueTasks(any())
    }
}

