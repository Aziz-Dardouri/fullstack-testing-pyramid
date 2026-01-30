# End-to-End Tests

E2E tests verify complete user workflows from the browser's perspective. They should:

- Test real user interactions through the UI
- Verify integration between frontend and backend
- Test complete scenarios from start to finish
- Run against a real browser

## Example Test Structure

```typescript
import { test, expect } from '@playwright/test'

test.describe('Feature Name', () => {
  test('should perform complete user workflow', async ({ page }) => {
    await page.goto('/')

    await page.click('button')
    await page.fill('input', 'value')

    await expect(page.locator('.result')).toBeVisible()
  })
})
```

## Running Tests

- `npm run test:e2e` - Run all E2E tests
- `npm run test:e2e:ui` - Run tests in UI mode (great for debugging)

## Tips

- Use data-testid attributes for stable selectors
- Wait for elements to be ready before interacting
- Test happy paths and error scenarios
- Keep tests independent and isolated
- Use Page Object Model for complex tests
