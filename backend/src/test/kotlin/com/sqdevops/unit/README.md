# Unit Tests

Unit tests focus on testing individual components in isolation. They should:

- Test a single class or method
- Mock external dependencies
- Be fast to execute
- Not require database or external services

## Example Test Structure

```kotlin
@Tag("unit")
class ServiceTest {
    @Test
    fun `test method name describing behavior`() {
        // Set up test data and mocks

        // Execute the method under test

        // Assert expected outcomes
    }
}
```

## Tips

- Use `@Mock` and `@InjectMocks` from Mockito
- Test edge cases and error conditions
- Keep tests independent of each other
- Use descriptive test names
