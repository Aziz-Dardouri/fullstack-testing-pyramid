package com.sqdevops

import org.springframework.boot.test.context.TestConfiguration
import org.springframework.context.annotation.Bean
import org.springframework.context.annotation.Profile

/**
 * Test configuration for integration tests.
 * Add any test-specific beans or configuration here.
 */
@TestConfiguration
@Profile("test")
class TestConfiguration {

    // Example: Mock external services or configure test-specific beans
}
