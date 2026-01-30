# Integration Tests

Integration tests verify that multiple components work together correctly. They should:

- Test component interactions and data flow
- Test integration with services/API layer
- Mock only external boundaries (like actual HTTP calls)
- Verify state management and context

## Example Test Structure

```typescript
import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import axios from 'axios'

jest.mock('axios')
const mockedAxios = axios as jest.Mocked<typeof axios>

describe('Feature Integration', () => {
  it('should handle complete feature workflow', async () => {
    // Arrange
    mockedAxios.get.mockResolvedValue({ data: [] })

    // Act
    render(<App />)
    const user = userEvent.setup()
    await user.click(screen.getByRole('button'))

    // Assert
    await waitFor(() => {
      expect(screen.getByText('result')).toBeInTheDocument()
    })
  })
})
```

## Tips

- Mock HTTP calls but test real component interactions
- Test error handling and loading states
- Use waitFor for async operations
- Test realistic user scenarios
- Verify side effects (API calls, state updates)
