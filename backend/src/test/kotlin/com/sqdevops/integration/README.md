# Integration Tests

Integration tests verify that multiple components work together correctly. They should:

- Test interactions between layers (controller -> service -> repository)
- Use real database connections (H2 in-memory)
- Test actual HTTP endpoints
- Verify data persistence and retrieval

## Example Test Structure

```kotlin
@Tag("integration")
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@AutoConfigureTestDatabase
class ControllerIntegrationTest {

    @Autowired
    private lateinit var testRestTemplate: TestRestTemplate

    @Test
    fun `test API endpoint with database interaction`() {
        // Prepare test data in database

        // Make HTTP request

        // Verify response and database state
    }
}
```

## Tips

- Use `@SpringBootTest` for full application context
- Use `TestRestTemplate` or `WebTestClient` for HTTP calls
- Clean up test data between tests (`@DirtiesContext` or `@Transactional`)
- Test realistic scenarios end-to-end
