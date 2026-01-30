package com.sqdevops.integration

import com.sqdevops.controller.ErrorResponse
import com.sqdevops.model.Task
import com.sqdevops.model.TaskStatus
import com.sqdevops.repository.TaskRepository
import org.junit.jupiter.api.Tag
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.BeforeEach
import org.junit.jupiter.api.Assertions.*
import org.springframework.beans.factory.annotation.Autowired
import org.springframework.boot.test.context.SpringBootTest
import org.springframework.boot.test.web.client.TestRestTemplate
import org.springframework.boot.test.web.server.LocalServerPort
import org.springframework.http.HttpStatus
import org.springframework.test.context.ActiveProfiles
import org.springframework.http.HttpMethod
import org.springframework.core.ParameterizedTypeReference
import org.springframework.http.HttpEntity
import java.time.LocalDateTime

@Tag("integration")
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@ActiveProfiles("test")
class TaskControllerIntegrationTest {

    @LocalServerPort
    private var port: Int = 0

    @Autowired
    private lateinit var restTemplate: TestRestTemplate

    @Autowired
    private lateinit var taskRepository: TaskRepository

    private fun baseUrl() = "http://localhost:$port/api/tasks"

    @BeforeEach
    fun cleanup() {
        taskRepository.deleteAll()
    }

    private fun createTaskObject(
        title: String = "Integration Task",
        priority: Int = 5,
        status: TaskStatus = TaskStatus.TODO
    ): Task {
        return Task(
            title = title,
            priority = priority,
            status = status,
            description = "Created via Integration Test"
        )
    }



    @Test
    fun `getAllTasks should return list of saved tasks`() {
        taskRepository.save(createTaskObject(title = "Task A"))
        taskRepository.save(createTaskObject(title = "Task B"))

        val response = restTemplate.exchange(
            baseUrl(),
            HttpMethod.GET,
            null,
            object : ParameterizedTypeReference<List<Task>>() {}
        )

        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals(2, response.body!!.size)
    }

    @Test
    fun `getTaskById should return task when exists`() {
        val savedTask = taskRepository.save(createTaskObject(title = "find Me"))
        val response = restTemplate.getForEntity(
            "${baseUrl()}/${savedTask.id}",
            Task::class.java
        )

        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals("find Me", response.body?.title)
    }

    @Test
    fun `getTaskById should return 404 when not found`() {
        val response = restTemplate.getForEntity(
            "${baseUrl()}/999",
            ErrorResponse::class.java
        )



        assertEquals(HttpStatus.NOT_FOUND, response.statusCode)
        assertEquals("Task not found with id: 999", response.body?.message)
    }

    @Test
    fun `createTask should create task and return 201 Created`() {
        val newTask = createTaskObject(title = "New Task")

        val response = restTemplate.postForEntity(
            baseUrl(),
            newTask,
            Task::class.java
        )

        assertEquals(HttpStatus.CREATED, response.statusCode)
        assertNotNull(response.body?.id)
        assertEquals("New Task", response.body?.title)

        assertEquals(1, taskRepository.count())
    }

    @Test
    fun `createTask should return 400 Bad Request for invalid input`() {
        val invalidTask = createTaskObject(title = "")

        val response = restTemplate.postForEntity(
            baseUrl(),
            invalidTask,
            ErrorResponse::class.java
        )

        assertEquals(HttpStatus.BAD_REQUEST, response.statusCode)
        assertEquals("Task title cannot be blank", response.body?.message)
        assertEquals(0, taskRepository.count())
    }

    @Test
    fun `updateTask should update task details`() {
        val savedTask = taskRepository.save(createTaskObject(title = "Original Title"))
        val updateRequest = savedTask.copy(title = "Updated Title", priority = 10)

        val requestEntity = HttpEntity(updateRequest)
        val response = restTemplate.exchange(
            "${baseUrl()}/${savedTask.id}",
            HttpMethod.PUT,
            requestEntity,
            Task::class.java
        )
        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals("Updated Title", response.body?.title)

        val dbTask = taskRepository.findById(savedTask.id!!).get()
        assertEquals("Updated Title", dbTask.title)
        assertEquals(10, dbTask.priority)
    }

    @Test
    fun `deleteTask should remove task and return 204 No Content`() {
        val savedTask = taskRepository.save(createTaskObject())

        val response = restTemplate.exchange(
            "${baseUrl()}/${savedTask.id}",
            HttpMethod.DELETE,
            null,
            Void::class.java
        )

        assertEquals(HttpStatus.NO_CONTENT, response.statusCode)
        assertFalse(taskRepository.existsById(savedTask.id!!))
    }

    @Test
    fun `completeTask should set task as comleted`() {
        val savedTask = taskRepository.save(createTaskObject(status = TaskStatus.TODO))

        val response = restTemplate.postForEntity(
            "${baseUrl()}/${savedTask.id}/complete",
            null,
            Task::class.java
        )
        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals(TaskStatus.COMPLETED, response.body?.status)
        assertNotNull(response.body?.updatedAt)
    }

    @Test
    fun `getTasksByStatus should return filtered list`() {
        taskRepository.save(createTaskObject(status = TaskStatus.TODO))
        taskRepository.save(createTaskObject(status = TaskStatus.IN_PROGRESS))
        taskRepository.save(createTaskObject(status = TaskStatus.IN_PROGRESS))

        val response = restTemplate.exchange(
            "${baseUrl()}/status/IN_PROGRESS",
            HttpMethod.GET,
            null,
            object : ParameterizedTypeReference<List<Task>>() {}
        )


        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals(2, response.body?.size)
        assertTrue(response.body!!.all { it.status == TaskStatus.IN_PROGRESS })
    }

    @Test
    fun `getHighPriorityTasks should return tasks with priority 8 or higher`() {
        taskRepository.save(createTaskObject(title = "Low", priority = 2))
        taskRepository.save(createTaskObject(title = "High", priority = 9))

        val response = restTemplate.exchange(
            "${baseUrl()}/high-priority",
            HttpMethod.GET,
            null,
            object : ParameterizedTypeReference<List<Task>>() {}
        )
        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals(1, response.body?.size)
        assertEquals("High", response.body!![0].title)
    }

    @Test
    fun `getOverdueTasks should return overdue tasks`() {
        val pastDate = LocalDateTime.now().minusDays(2)
        val futureDate = LocalDateTime.now().plusDays(2)

        taskRepository.save(createTaskObject(title = "Overdue").apply { dueDate = pastDate })
        taskRepository.save(createTaskObject(title = "On Time").apply { dueDate = futureDate })

        val response = restTemplate.exchange(
            "${baseUrl()}/overdue",
            HttpMethod.GET,
            null,
            object : ParameterizedTypeReference<List<Task>>() {}
        )

        assertEquals(HttpStatus.OK, response.statusCode)
        assertEquals(1, response.body?.size)
        assertEquals("Overdue", response.body!![0].title)
    }
}
