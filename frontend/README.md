# Frontend - SQ DevOps Assignment

TypeScript/React web application for task management.

## Technology Stack

- **Language**: TypeScript 5.3
- **Framework**: React 18.2
- **Build Tool**: Vite 5.0
- **Testing**: Jest 29, React Testing Library, Playwright
- **HTTP Client**: Axios

## Quick Start

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Run unit tests
npm run test:unit

# Run integration tests
npm run test:integration

# Run all Jest tests
npm test

# Run E2E tests
npm run test:e2e

# Run E2E tests in UI mode
npm run test:e2e:ui

# Generate coverage report
npm run test:coverage

# Type checking
npm run type-check

# Build for production
npm run build
```

## Application Structure

```
src/
├── components/          # React components
│   ├── TaskList.tsx
│   └── TaskForm.tsx
├── services/           # API service layer
│   └── taskService.ts
├── types/              # TypeScript definitions
│   └── Task.ts
├── __tests__/          # Test files
│   ├── unit/          # Unit tests (TODO)
│   └── integration/   # Integration tests (TODO)
├── App.tsx            # Main app component
├── main.tsx           # Entry point
└── index.css          # Global styles
```

## Testing Structure

```
src/__tests__/
├── unit/              # Component & service unit tests (TODO)
└── integration/       # Integration tests (TODO)

e2e-tests/             # End-to-end tests (TODO)
```

## Components Overview

### TaskList
Displays a list of tasks with actions (complete, delete).

**Props:**
- `tasks: Task[]` - Array of tasks to display
- `onTaskClick?: (task: Task) => void` - Click handler
- `onDeleteClick?: (taskId: number) => void` - Delete handler
- `onCompleteClick?: (taskId: number) => void` - Complete handler

### TaskForm
Form for creating new tasks with validation.

**Props:**
- `onSubmit: (task: CreateTaskRequest) => void` - Submit handler
- `isLoading?: boolean` - Loading state

### App
Main application component managing state and API calls.

## API Service

All API calls go through `src/services/taskService.ts`:

```typescript
// Get all tasks
await getAllTasks()

// Create task
await createTask({ title: "Task", priority: 5 })

// Update task
await updateTask(id, updatedTask)

// Delete task
await deleteTask(id)

// Complete task
await completeTask(id)
```

## Testing Requirements

### Unit Tests (`src/__tests__/unit/`)

Write tests for:

1. **TaskList Component**
   - Renders empty state
   - Renders task list
   - Click handlers work
   - Conditional rendering

2. **TaskForm Component**
   - Form renders correctly
   - Input changes update state
   - Validation works
   - Submit handler called with correct data
   - Reset functionality

3. **API Service**
   - Mock axios calls
   - Test all service functions
   - Test error handling

Example:
```typescript
import { render, screen } from '@testing-library/react'
import { TaskList } from '../../components/TaskList'
import { TaskStatus } from '../../types/Task'

describe('TaskList', () => {
  it('should render empty state when no tasks', () => {
    render(<TaskList tasks={[]} />)
    expect(screen.getByTestId('empty-state')).toBeInTheDocument()
  })

  it('should render tasks', () => {
    const tasks = [{
      id: 1,
      title: 'Test Task',
      status: TaskStatus.TODO,
      priority: 5
    }]
    render(<TaskList tasks={tasks} />)
    expect(screen.getByText('Test Task')).toBeInTheDocument()
  })
})
```

### Integration Tests (`src/__tests__/integration/`)

Write tests for:

1. **App Component**
   - Initial data loading
   - Task creation flow
   - Task deletion flow
   - Task completion flow
   - Filter functionality
   - Error handling

Example:
```typescript
import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import axios from 'axios'
import App from '../../App'

jest.mock('axios')
const mockedAxios = axios as jest.Mocked<typeof axios>

describe('App Integration', () => {
  beforeEach(() => {
    mockedAxios.get.mockResolvedValue({ data: [] })
  })

  it('should load and display tasks', async () => {
    const tasks = [{ id: 1, title: 'Test', status: 'TODO', priority: 5 }]
    mockedAxios.get.mockResolvedValue({ data: tasks })

    render(<App />)

    await waitFor(() => {
      expect(screen.getByText('Test')).toBeInTheDocument()
    })
  })

  it('should create new task', async () => {
    mockedAxios.post.mockResolvedValue({
      data: { id: 1, title: 'New Task', status: 'TODO', priority: 5 }
    })

    render(<App />)
    const user = userEvent.setup()

    await user.type(screen.getByTestId('title-input'), 'New Task')
    await user.click(screen.getByTestId('submit-button'))

    await waitFor(() => {
      expect(mockedAxios.post).toHaveBeenCalled()
    })
  })
})
```

### E2E Tests (`e2e-tests/`)

Write tests for:

1. **Complete User Workflows**
   - Create task workflow
   - Delete task workflow
   - Complete task workflow
   - Filter tasks workflow
   - Error scenarios

Example:
```typescript
import { test, expect } from '@playwright/test'

test.describe('Task Management', () => {
  test('should create a new task', async ({ page }) => {
    await page.goto('/')

    // Fill form
    await page.fill('[data-testid="title-input"]', 'E2E Test Task')
    await page.fill('[data-testid="description-input"]', 'Test description')
    await page.selectOption('[data-testid="priority-input"]', '8')

    // Submit
    await page.click('[data-testid="submit-button"]')

    // Verify task appears
    await expect(page.locator('text=E2E Test Task')).toBeVisible()
  })

  test('should delete a task', async ({ page }) => {
    await page.goto('/')

    // Create a task first
    await page.fill('[data-testid="title-input"]', 'Task to Delete')
    await page.click('[data-testid="submit-button"]')

    // Wait for task to appear
    await expect(page.locator('text=Task to Delete')).toBeVisible()

    // Delete it
    await page.click('[data-testid^="delete-btn-"]')

    // Verify it's gone
    await expect(page.locator('text=Task to Delete')).not.toBeVisible()
  })

  test('should complete a task', async ({ page }) => {
    await page.goto('/')

    // Create a task
    await page.fill('[data-testid="title-input"]', 'Task to Complete')
    await page.click('[data-testid="submit-button"]')

    // Complete it
    await page.click('[data-testid^="complete-btn-"]')

    // Verify status changed
    await expect(page.locator('text=COMPLETED')).toBeVisible()
  })
})
```

## Running E2E Tests

First-time setup:
```bash
npx playwright install
```

Run tests:
```bash
# Headless mode
npm run test:e2e

# UI mode (interactive)
npm run test:e2e:ui

# Run specific test file
npx playwright test e2e-tests/tasks.spec.ts

# Run in specific browser
npx playwright test --project=chromium
```

## Test Selectors

All interactive elements have `data-testid` attributes:
- Form inputs: `title-input`, `description-input`, `priority-input`, `due-date-input`
- Buttons: `submit-button`, `reset-button`, `complete-btn-{id}`, `delete-btn-{id}`
- Display elements: `task-list`, `task-item-{id}`, `empty-state`, `loading`

## Coverage Reports

Coverage report is generated in `coverage/lcov-report/index.html`

Open in browser:
```bash
npm run test:coverage
open coverage/lcov-report/index.html
```

## Configuration Files

- `jest.config.ts` - Jest configuration
- `playwright.config.ts` - Playwright configuration
- `tsconfig.json` - TypeScript configuration
- `vite.config.ts` - Vite build configuration

## Tips

1. Use `data-testid` attributes for stable selectors
2. Mock axios in unit/integration tests
3. Use `waitFor` for async operations
4. Use `userEvent` instead of `fireEvent` for realistic interactions
5. Test user behavior, not implementation details
6. Keep tests independent and isolated
7. Use Playwright's auto-waiting in E2E tests
