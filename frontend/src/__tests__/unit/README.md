# Unit Tests

Unit tests focus on testing individual functions, utilities, or components in isolation. They should:

- Test single functions or components
- Mock external dependencies and API calls
- Be fast to execute
- Not require DOM or network access (except for component rendering)

## Example Test Structure

```typescript
import { render, screen } from '@testing-library/react'
import { ComponentName } from '../../components/ComponentName'

describe('ComponentName', () => {
  it('should render correctly', () => {
    // Arrange
    const props = { /* test props */ }

    // Act
    render(<ComponentName {...props} />)

    // Assert
    expect(screen.getByText('expected text')).toBeInTheDocument()
  })
})
```

## Tips

- Use React Testing Library for component tests
- Mock API calls with jest.mock()
- Test user interactions with @testing-library/user-event
- Focus on behavior, not implementation
- Keep tests simple and readable
