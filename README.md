# SQ Assignment - Testing Practice Project

A complete full-stack application designed for students to practice writing unit tests, integration tests, and end-to-end tests. This project includes a Kotlin/Spring Boot backend and a TypeScript/React frontend, both configured with comprehensive testing frameworks.

## Project Overview

This is a **Task Management Application** that provides:
- RESTful API for CRUD operations on tasks
- Web interface for task management
- Complete testing infrastructure (no test implementations)

**Your Goal**: Write tests for all three layers of the testing pyramid:
1. **Unit Tests** - Test individual functions and components in isolation
2. **Integration Tests** - Test component interactions and API endpoints
3. **End-to-End Tests** - Test complete user workflows

## Project Structure

```
sq-devops-assignment/
├── backend/                    # Kotlin/Spring Boot backend
│   ├── src/
│   │   ├── main/kotlin/com/sqdevops/
│   │   │   ├── controller/    # REST API controllers
│   │   │   ├── service/       # Business logic layer
│   │   │   ├── repository/    # Data access layer
│   │   │   ├── model/         # Domain entities
│   │   │   └── Application.kt # Main application
│   │   ├── test/kotlin/com/sqdevops/
│   │   │   ├── unit/          # Unit tests (TODO: Write tests here)
│   │   │   ├── integration/   # Integration tests (TODO: Write tests here)
│   │   │   └── TestConfiguration.kt
│   │   └── resources/
│   │       └── application.yml # Application configuration
│   └── build.gradle.kts       # Build configuration
│
└── frontend/                  # TypeScript/React frontend
    ├── src/
    │   ├── components/        # React components
    │   ├── services/          # API service layer
    │   ├── types/             # TypeScript type definitions
    │   └── __tests__/
    │       ├── unit/          # Unit tests (TODO: Write tests here)
    │       └── integration/   # Integration tests (TODO: Write tests here)
    ├── e2e-tests/             # E2E tests (TODO: Write tests here)
    ├── package.json           # Dependencies and scripts
    ├── jest.config.ts         # Jest configuration
    └── playwright.config.ts   # Playwright configuration
```

## Prerequisites

### Option 1: Using DevContainer (Recommended)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- [Dev Containers Extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

**Setup**: Open the project in VS Code and click "Reopen in Container" when prompted. Everything will be configured automatically!

See [.devcontainer/README.md](.devcontainer/README.md) for details.

### Option 2: Local Installation

#### Backend
- Java 21 LTS or newer (Java 25 recommended)
- Gradle 8.x (wrapper included)

#### Frontend
- Node.js 18.x or higher
- npm 9.x or higher

## Setup Instructions

> **Note**: If using DevContainer, these steps are done automatically. Just run the applications (skip step 2 of the setups)!

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Build the project:
   ```bash
   ./gradlew build -x test
   ```
   (Using `-x test` skips tests since none are implemented yet)

3. Run the application:
   ```bash
   ./gradlew bootRun
   ```

4. The backend will start on `http://localhost:8080`

5. Access H2 Database Console (optional):
   - URL: `http://localhost:8080/h2-console`
   - JDBC URL: `jdbc:h2:mem:testdb`
   - Username: `sa`
   - Password: (leave empty)

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

4. The frontend will start on `http://localhost:3000`

## Available API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks` | Get all tasks |
| GET | `/api/tasks/{id}` | Get task by ID |
| POST | `/api/tasks` | Create a new task |
| PUT | `/api/tasks/{id}` | Update a task |
| DELETE | `/api/tasks/{id}` | Delete a task |
| GET | `/api/tasks/status/{status}` | Get tasks by status |
| GET | `/api/tasks/high-priority` | Get high priority tasks |
| GET | `/api/tasks/overdue` | Get overdue tasks |
| POST | `/api/tasks/{id}/complete` | Mark task as complete |

## Testing Requirements

### Backend Testing

#### Unit Tests (`backend/src/test/kotlin/com/sqdevops/unit/`)

Write unit tests for:

1. **Model/Entity Tests**
   - Test `Task.isOverdue()` method
   - Test `Task.complete()` method
   - Test `Task.isHighPriority()` method
   - Test edge cases for date calculations

2. **Service Layer Tests**
   - Mock the repository using Mockito
   - Test `TaskService` business logic
   - Test validation logic
   - Test error handling (TaskNotFoundException, InvalidTaskException)
   - Test all CRUD operations with mocked dependencies

3. **Test Structure**
   ```kotlin
   @Tag("unit")
   class TaskServiceTest {
       @Mock
       private lateinit var taskRepository: TaskRepository

       @InjectMocks
       private lateinit var taskService: TaskService

       @Test
       fun `should return all tasks`() {
           // TODO: Implement test
       }
   }
   ```

4. **Run Unit Tests**
   ```bash
   ./gradlew unitTest
   ```

#### Integration Tests (`backend/src/test/kotlin/com/sqdevops/integration/`)

Write integration tests for:

1. **Repository Tests**
   - Test custom query methods
   - Test data persistence
   - Test findByStatus, findOverdueTasks, etc.

2. **Controller Integration Tests**
   - Use `@SpringBootTest` and `TestRestTemplate`
   - Test all API endpoints with real database
   - Test request/response serialization
   - Test error responses (404, 400)
   - Test HTTP status codes

3. **Test Structure**
   ```kotlin
   @Tag("integration")
   @SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
   @AutoConfigureTestDatabase
   class TaskControllerIntegrationTest {
       @Autowired
       private lateinit var restTemplate: TestRestTemplate

       @Autowired
       private lateinit var taskRepository: TaskRepository

       @Test
       fun `should create task via API`() {
           // TODO: Implement test
       }
   }
   ```

4. **Run Integration Tests**
   ```bash
   ./gradlew integrationTest
   ```

5. **Run All Tests**
   ```bash
   ./gradlew test
   ```

6. **Generate Coverage Report**
   ```bash
   ./gradlew test jacocoTestReport
   ```
   Report will be in `build/reports/jacoco/test/html/index.html`

### Frontend Testing

#### Unit Tests (`frontend/src/__tests__/unit/`)

Write unit tests for:

1. **Component Tests**
   - Test `TaskList` component rendering
   - Test `TaskForm` component and validation
   - Test user interactions (clicks, form inputs)
   - Test conditional rendering
   - Test props handling

2. **Service Tests**
   - Mock axios using `jest.mock('axios')`
   - Test all API service functions
   - Test error handling
   - Test data transformation

3. **Test Structure**
   ```typescript
   import { render, screen } from '@testing-library/react'
   import { TaskList } from '../../components/TaskList'

   describe('TaskList', () => {
     it('should render empty state', () => {
       render(<TaskList tasks={[]} />)
       expect(screen.getByTestId('empty-state')).toBeInTheDocument()
     })
   })
   ```

4. **Run Unit Tests**
   ```bash
   npm run test:unit
   ```

#### Integration Tests (`frontend/src/__tests__/integration/`)

Write integration tests for:

1. **Component Integration**
   - Test `App` component with mocked API
   - Test data flow between components
   - Test state management
   - Test error handling and loading states
   - Test complete workflows (create, delete, complete tasks)

2. **Test Structure**
   ```typescript
   import { render, screen, waitFor } from '@testing-library/react'
   import userEvent from '@testing-library/user-event'
   import axios from 'axios'
   import App from '../../App'

   jest.mock('axios')
   const mockedAxios = axios as jest.Mocked<typeof axios>

   describe('App Integration', () => {
     it('should load and display tasks', async () => {
       mockedAxios.get.mockResolvedValue({ data: [/* tasks */] })
       render(<App />)
       await waitFor(() => {
         expect(screen.getByTestId('task-list')).toBeInTheDocument()
       })
     })
   })
   ```

3. **Run Integration Tests**
   ```bash
   npm run test:integration
   ```

4. **Run All Tests**
   ```bash
   npm test
   ```

5. **Generate Coverage Report**
   ```bash
   npm run test:coverage
   ```
   Report will be in `coverage/lcov-report/index.html`

#### End-to-End Tests (`frontend/e2e-tests/`)

Write E2E tests for:

1. **User Workflows**
   - Test complete task creation workflow
   - Test task deletion workflow
   - Test task completion workflow
   - Test filtering tasks by status
   - Test error scenarios

2. **Test Structure**
   ```typescript
   import { test, expect } from '@playwright/test'

   test.describe('Task Management', () => {
     test('should create a new task', async ({ page }) => {
       await page.goto('/')
       await page.fill('[data-testid="title-input"]', 'New Task')
       await page.click('[data-testid="submit-button"]')
       await expect(page.locator('text=New Task')).toBeVisible()
     })
   })
   ```

3. **Run E2E Tests**
   ```bash
   # Install browsers first (one-time)
   npx playwright install

   # Run tests
   npm run test:e2e

   # Run tests in UI mode (great for debugging)
   npm run test:e2e:ui
   ```

## Testing Best Practices

### General Guidelines
1. **Use descriptive test names**: `should create task when valid data provided`
2. **Test one thing per test**: Keep tests focused and simple
3. **Mock external dependencies**: Don't make real API calls in unit tests
4. **Clean up after tests**: Ensure tests don't affect each other

### Backend-Specific
- Use `@Tag("unit")` and `@Tag("integration")` to separate test types
- Mock dependencies in unit tests with Mockito
- Use in-memory H2 database for integration tests
- Use `@Transactional` for tests that modify data
- Test both success and error scenarios

### Frontend-Specific
- Use React Testing Library's `getByTestId` for selecting elements
- Use `waitFor` for async operations
- Mock axios for unit/integration tests
- Use Playwright's auto-waiting features in E2E tests
- Test user interactions with `@testing-library/user-event`

## Coverage Goals

Work towards these coverage targets:

- **Backend**: 70% line coverage, 60% branch coverage
- **Frontend**: 70% line coverage, 60% branch coverage

Run coverage reports regularly to track progress:
```bash
# Backend
cd backend && ./gradlew test jacocoTestReport

# Frontend
cd frontend && npm run test:coverage
```

## Common Issues

### Backend Issues

**Port 8080 already in use**
- Stop any application using port 8080
- On Windows: Use Task Manager or `netstat -ano | findstr :8080`
- On Linux/Mac: Use `lsof -ti:8080 | xargs kill -9` or equivalent

**Gradle build fails**
```bash
# Clean and rebuild
./gradlew clean build -x test
```

### Frontend Issues

**Port 3000 already in use**
- Stop any application using port 3000
- On Windows: Use Task Manager or `netstat -ano | findstr :3000`
- On Linux/Mac: Use `lsof -ti:3000 | xargs kill -9` or equivalent

**Module not found**
```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

**Playwright browser not found**
```bash
npx playwright install
```

## Learning Resources

### Testing Concepts
- [Testing Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
- [AAA Pattern](https://automationpanda.com/2020/07/07/arrange-act-assert-a-pattern-for-writing-good-tests/)

### Backend Testing
- [JUnit 5 User Guide](https://junit.org/junit5/docs/current/user-guide/)
- [Mockito Documentation](https://javadoc.io/doc/org.mockito/mockito-core/latest/org/mockito/Mockito.html)
- [AssertJ Documentation](https://assertj.github.io/doc/)
- [Spring Boot Testing](https://docs.spring.io/spring-boot/reference/testing/index.html)
- [REST Assured](https://rest-assured.io/)
- [Testcontainers](https://testcontainers.com/)
- [JaCoCo Documentation](https://www.jacoco.org/jacoco/trunk/doc/)

### Frontend Testing
- [Jest Documentation](https://jestjs.io/docs/getting-started)
- [React Testing Library](https://testing-library.com/docs/react-testing-library/intro/)
- [Testing Library User Event](https://testing-library.com/docs/user-event/intro)
- [Testing Library Jest-DOM](https://testing-library.com/docs/ecosystem-jest-dom/)
- [Playwright Documentation](https://playwright.dev/docs/intro)

## Assignment Tips

1. **Start with Unit Tests**: They're the easiest to write and fastest to run
2. **Test the Happy Path First**: Get basic functionality tests working
3. **Add Edge Cases**: Test boundary conditions, null values, empty arrays
4. **Test Error Handling**: Verify exceptions and error messages
5. **Use Coverage Reports**: Identify untested code paths
6. **Refactor Tests**: Keep tests clean and maintainable like production code
7. **Run Tests Often**: Make testing part of your development workflow

## Next Steps

1. Read through the README files in test directories:
   - `backend/src/test/kotlin/com/sqdevops/unit/README.md`
   - `backend/src/test/kotlin/com/sqdevops/integration/README.md`
   - `frontend/src/__tests__/unit/README.md`
   - `frontend/src/__tests__/integration/README.md`
   - `frontend/e2e-tests/README.md`

2. Explore the application code to understand what needs testing

3. Start writing tests following the examples provided

4. Run tests frequently and check coverage reports

5. Iterate and improve test quality

## CI/CD Pipeline

This project includes a comprehensive GitLab CI/CD pipeline that automatically evaluates your test implementation and determines if you pass the assignment.

### How It Works

Every time you push code to GitLab, the pipeline:

1. **Builds** your backend and frontend applications
2. **Runs all tests** (unit, integration, and E2E)
3. **Measures code coverage** using JaCoCo (backend) and Jest (frontend)
4. **Calculates your score** based on test count and coverage
5. **Generates reports** showing your progress
6. **Passes or fails** the pipeline based on whether you meet BOTH requirements:
   - Score ≥ 50 points
   - Overall coverage ≥ 40%

### Scoring System

The assignment is scored out of **100 points**.

**To pass the assignment, you must meet BOTH requirements:**
1. Score at least **50 points**
2. Achieve at least **40% overall test coverage**

#### Backend Tests (40 points)
- **Unit Tests** (15 points): Minimum 8 tests, optimal 20+ tests
  - Test Task model methods (isOverdue, complete, isHighPriority)
  - Test TaskService business logic with mocked dependencies
- **Integration Tests** (10 points): Minimum 5 tests, optimal 15+ tests
  - Test Repository queries (findByStatus, findOverdueTasks, etc.)
  - Test Controller endpoints with real database
- **Coverage** (15 points): 70% line coverage = full points

#### Frontend Tests (50 points)
- **Unit Tests** (15 points): Minimum 8 tests, optimal 20+ tests
  - Test TaskList and TaskForm components
  - Test taskService with mocked axios
- **Integration Tests** (10 points): Minimum 3 tests, optimal 8+ tests
  - Test App component with mocked API
  - Test data flow between components
- **E2E Tests** (10 points): Minimum 5 tests, optimal 10+ tests
  - Test complete user workflows
  - Test CRUD operations end-to-end
- **Coverage** (15 points): 70% line coverage = full points

#### Test Quality (10 points)
- **All Tests Passing** (10 points): No test failures

### Viewing Your Results

#### Pipeline Status
- **Green checkmark (✓)**: You passed! Score ≥ 50 points AND coverage ≥ 40%
- **Red X (✗)**: Not yet passing. Either score < 50 points OR coverage < 40%

#### Artifacts
After each pipeline run, you can download these artifacts:

1. **`test-results/summary.json`**
   - Machine-readable scoring data
   - Overall pass/fail status
   - Detailed breakdown by category

2. **`test-results/detailed-report.html`**
   - Beautiful HTML report with visual progress
   - Complete test breakdown
   - Specific recommendations for improvement
   - Open in browser to view

3. **Coverage Reports**
   - `backend/build/reports/jacoco/test/html/index.html` - Backend coverage
   - `frontend/coverage/lcov-report/index.html` - Frontend coverage

4. **Test Results**
   - JUnit XML files for all test runs
   - Playwright traces for E2E test debugging

#### Checking Your Score

**Option 1: Pipeline Logs**
Click on the `evaluate-submission` job in GitLab CI to see:
```
=== EVALUATION SUMMARY ===
📦 BACKEND (26.0/40 points)
  Unit Tests:        12 tests, 12.0/15 pts
  Integration Tests: 6 tests, 6.0/10 pts
  Coverage:          58.5% line, 8.0/15 pts

🎨 FRONTEND (34.0/50 points)
  Unit Tests:        10 tests, 10.0/15 pts
  Integration Tests: 4 tests, 4.0/10 pts
  E2E Tests:         5 tests, 5.0/10 pts
  Coverage:          62.0% line, 5.0/15 pts

✨ QUALITY (10.0/10 points)
  Test Passing:      10.0/10 pts

TOTAL SCORE:    70.0/100 points
OVERALL COVERAGE: 60.3%
STATUS:         ✅ PASSED (Score ≥ 50 and Coverage ≥ 40%)
```

**Option 2: Download HTML Report**
1. Go to CI/CD → Pipelines
2. Click on the latest pipeline
3. Click "Browse" on the right side
4. Download `test-results/detailed-report.html`
5. Open it in your browser

### Pipeline Stages

The pipeline runs in these stages:

1. **build** - Compiles backend (Gradle) and frontend (npm)
2. **test-backend** - Runs backend unit & integration tests, generates coverage
3. **test-frontend** - Runs frontend unit & integration tests, generates coverage
4. **test-e2e** - Runs Playwright E2E tests (starts both backend and frontend)
5. **evaluate** - Calculates score and determines pass/fail

### Tips for Success

1. **Run tests locally first** before pushing
   ```bash
   # Backend
   cd backend && ./gradlew test jacocoTestReport
   
   # Frontend
   cd frontend && npm run test:coverage
   
   # E2E
   cd frontend && npm run test:e2e
   ```

2. **Check coverage reports** to find untested code
   - Backend: `backend/build/reports/jacoco/test/html/index.html`
   - Frontend: `frontend/coverage/lcov-report/index.html`
   - **Remember**: You need at least 40% overall coverage to pass!

3. **Start with unit tests** - They're easiest and worth the most points

4. **Make sure tests pass** - Failing tests reduce your quality score

5. **Push frequently** - The pipeline gives you immediate feedback

6. **Read the feedback** - The evaluation provides specific suggestions

### Manual Re-evaluation

If you want to re-run just the evaluation (without running all tests again):
1. Go to CI/CD → Pipelines
2. Click on your latest pipeline
3. Find the `re-evaluate` job
4. Click the play button (▶) to run it manually

This is useful for debugging the scoring logic or checking your results again.

### Troubleshooting

**Pipeline fails at build stage:**
- Make sure your code compiles locally first
- Check for syntax errors or missing dependencies

**Tests run but score is lower than expected:**
- Download the detailed HTML report for specifics
- Check that tests are properly tagged (@Tag("unit") vs @Tag("integration"))
- Verify tests are in the correct directories
- Make sure all tests pass (failures reduce quality score)
- Verify your overall coverage meets the 40% minimum requirement

**E2E tests fail:**
- E2E tests require both backend and frontend running
- Check `backend.log` and `frontend.log` in artifacts
- Tests may be flaky - run again to confirm

**Pipeline takes too long:**
- Backend and frontend tests run in parallel (faster)
- E2E tests take longest (start browser, run workflows)
- Normal runtime: 5-10 minutes total

## Support

If you encounter issues:
1. Check the application logs for error messages
2. Review test configuration files
3. Ensure all dependencies are installed
4. Verify you're using the correct Java/Node versions
5. Check the CI/CD pipeline logs for detailed error messages
6. Download and review the detailed HTML report from artifacts

Good luck with your testing assignment! 🚀
