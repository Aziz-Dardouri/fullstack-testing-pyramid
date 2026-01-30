# Backend - SQ DevOps Assignment

Kotlin/Spring Boot REST API for task management.

## Technology Stack

- **Language**: Kotlin 2.1.0
- **Framework**: Spring Boot 3.4.1
- **Java Target**: Java 21 LTS (runs on Java 21+)
- **Database**: H2 (in-memory)
- **Build Tool**: Gradle 8.11.1
- **Testing**: JUnit 5, Mockito, Spring Boot Test

## Quick Start

```bash
# Build the project
./gradlew build -x test

# Run the application
./gradlew bootRun

# Run unit tests only
./gradlew unitTest

# Run integration tests only
./gradlew integrationTest

# Run all tests
./gradlew test

# Generate test coverage report
./gradlew test jacocoTestReport
```

## Application Structure

```
src/main/kotlin/com/sqdevops/
├── controller/          # REST API endpoints
│   └── TaskController.kt
├── service/            # Business logic
│   └── TaskService.kt
├── repository/         # Data access
│   └── TaskRepository.kt
├── model/              # Domain entities
│   └── Task.kt
└── Application.kt      # Main application class
```

## Testing Structure

```
src/test/kotlin/com/sqdevops/
├── unit/               # Unit tests (TODO)
├── integration/        # Integration tests (TODO)
└── TestConfiguration.kt
```

## API Documentation

### Task Entity

```json
{
  "id": 1,
  "title": "Complete assignment",
  "description": "Write tests for the application",
  "status": "TODO",
  "priority": 8,
  "createdAt": "2024-01-15T10:30:00",
  "updatedAt": "2024-01-15T11:00:00",
  "dueDate": "2024-01-20T23:59:59"
}
```

### Status Values
- `TODO`
- `IN_PROGRESS`
- `COMPLETED`
- `CANCELLED`

### Endpoints

See main README.md for complete API documentation.

## Testing Requirements

### Unit Tests

Write tests for:
1. **Task Model**
   - `isOverdue()` logic
   - `complete()` state changes
   - `isHighPriority()` priority checks

2. **TaskService**
   - All CRUD operations with mocked repository
   - Validation logic
   - Error handling
   - Business rules

Example:
```kotlin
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

    @Test
    fun `should return all tasks`() {
        val tasks = listOf(Task(title = "Test", priority = 5))
        `when`(taskRepository.findAll()).thenReturn(tasks)

        val result = taskService.getAllTasks()

        assertEquals(1, result.size)
        verify(taskRepository).findAll()
    }
}
```

### Integration Tests

Write tests for:
1. **Repository**
   - Custom query methods
   - Data persistence
   - Relationships

2. **Controller**
   - All API endpoints
   - Request/response serialization
   - HTTP status codes
   - Error handling

Example:
```kotlin
@Tag("integration")
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@AutoConfigureTestDatabase
class TaskControllerIntegrationTest {

    @Autowired
    private lateinit var restTemplate: TestRestTemplate

    @Autowired
    private lateinit var taskRepository: TaskRepository

    @BeforeEach
    fun cleanup() {
        taskRepository.deleteAll()
    }

    @Test
    fun `should create task via API`() {
        val task = Task(title = "Test Task", priority = 5)

        val response = restTemplate.postForEntity(
            "/api/tasks",
            task,
            Task::class.java
        )

        assertEquals(HttpStatus.CREATED, response.statusCode)
        assertNotNull(response.body?.id)
    }
}
```

## Database Access

H2 Console: http://localhost:8080/h2-console
- JDBC URL: `jdbc:h2:mem:testdb`
- Username: `sa`
- Password: (empty)

## Configuration

### application.yml

Main application configuration in `src/main/resources/application.yml`

### application-test.yml

Test-specific configuration in `src/test/resources/application-test.yml`

## Coverage Reporting

Coverage reports are generated in `build/reports/jacoco/test/html/index.html`

Current thresholds are set to 0% to allow incremental improvement. Increase these as you add tests.

## Tips

1. Use `@Tag("unit")` and `@Tag("integration")` to separate test types
2. Mock external dependencies in unit tests
3. Use real database (H2) in integration tests
4. Test both success and failure scenarios
5. Use descriptive test names with backticks

## Common Issues & Solutions

### Tests show "up-to-date" without running

**Problem**: Running `./gradlew test` shows:
```
BUILD SUCCESSFUL in 919ms
6 actionable tasks: 6 up-to-date
```

**Cause**: Gradle's incremental build optimization skips tests when nothing has changed.

**Solutions**:

**Force re-run all tests**:
   ```bash
   ./gradlew test --rerun-tasks
   ```
