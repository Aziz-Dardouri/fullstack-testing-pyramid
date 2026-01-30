import { test , expect } from '@playwright/test'

/**
 * Empty E2E tests using Playwright.
 * Tests are kept as placeholders but perform no actual assertions.
 */

test.describe.configure({ mode: 'serial' })
const API_URL = 'http://localhost:8080/api/tasks'

const mockTask1 = {
  id: 1,
  title: 'E2E Task 1',
  description: 'Testing Description',
  status: 'TODO',
  priority: 5,
  createdAt: '2026-01-01',
}
const mockTask2 = {
  id: 2,
  title: 'E2E Task 2',
  description: 'Another Task',
  status: 'IN_PROGRESS',
  priority: 8,
  createdAt: '2026-01-02',
}

test.describe('Task Management', () => {
  test.beforeEach(async ({ page }) => {

    await page.goto('/')
  })

  test('should create a new task successfully', async ({ page }) => {
    await page.route(API_URL, async route => {
      if (route.request().method() === 'POST') {
        await route.fulfill({ json: mockTask1 })
      } else if (route.request().method() === 'GET') {
        await route.fulfill({ json: [mockTask1] })
      }
    })
    await page.fill('[data-testid="title-input"]', 'E2E Task 1')
    await page.fill('[data-testid="description-input"]', 'Testing Description')
    await page.fill('[data-testid="priority-input"]', '5')
    await page.click('[data-testid="submit-button"]')
    await expect(page.locator(`text=${mockTask1.title}`)).toBeVisible()
    await expect(page.locator(`text=${mockTask1.description}`)).toBeVisible()
  })

  test('should delete a task', async ({ page }) => {
    await page.route(API_URL, async route => {
      if (route.request().method() === 'GET') {
        await route.fulfill({ json: [mockTask1] })
      } else if (route.request().method() === 'DELETE') {
        await route.fulfill({ status: 200 })
      }
    })
    
    await page.reload()
    await expect(page.locator(`[data-testid="task-item-${mockTask1.id}"]`)).toBeVisible()
    await page.route(API_URL, async route => {
      if (route.request().method() === 'GET') {
        await route.fulfill({ json: [] })
      }
    })

    await page.click(`[data-testid="delete-btn-${mockTask1.id}"]`)

    await expect(page.locator(`[data-testid="task-item-${mockTask1.id}"]`)).not.toBeVisible()
  })


  test('should filter tasks by status', async ({ page }) => {
    await page.route(API_URL, async route => {
        await route.fulfill({ json: [mockTask1, mockTask2] })
    })
    await page.reload()

    await expect(page.locator(`text=${mockTask1.title}`)).toBeVisible()
    await expect(page.locator(`text=${mockTask2.title}`)).toBeVisible()

    await page.route(`${API_URL}/status/IN_PROGRESS`, async route => {
      await route.fulfill({ json: [mockTask2] })
    })

    await page.selectOption('[data-testid="status-filter"]', 'IN_PROGRESS')



    await expect(page.locator(`text=${mockTask2.title}`)).toBeVisible()
    await expect(page.locator(`text=${mockTask1.title}`)).not.toBeVisible()
  })

})