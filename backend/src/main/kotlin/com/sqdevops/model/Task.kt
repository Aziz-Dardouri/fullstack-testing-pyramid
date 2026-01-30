package com.sqdevops.model

import jakarta.persistence.*
import java.time.LocalDateTime

/**
 * Task entity representing a to-do item.
 * Students should write tests for:
 * - Entity validation
 * - Business logic methods
 * - Edge cases
 */
@Entity
@Table(name = "tasks")
data class Task(
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    val id: Long? = null,

    @Column(nullable = false)
    var title: String,

    @Column(length = 1000)
    var description: String? = null,

    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    var status: TaskStatus = TaskStatus.TODO,

    @Column(nullable = false)
    var priority: Int = 0,

    @Column(name = "created_at", nullable = false)
    val createdAt: LocalDateTime = LocalDateTime.now(),

    @Column(name = "updated_at")
    var updatedAt: LocalDateTime? = null,

    @Column(name = "due_date")
    var dueDate: LocalDateTime? = null
) {
    /**
     * Business logic: Check if task is overdue
     * TODO: Students should write unit tests for this method
     */
    fun isOverdue(): Boolean {
        return dueDate?.isBefore(LocalDateTime.now()) == true && status != TaskStatus.COMPLETED
    }

    /**
     * Business logic: Mark task as completed
     * TODO: Students should write unit tests for this method
     */
    fun complete() {
        status = TaskStatus.COMPLETED
        updatedAt = LocalDateTime.now()
    }

    /**
     * Business logic: Check if task is high priority
     * TODO: Students should write unit tests for this method
     */
    fun isHighPriority(): Boolean = priority >= 8
}

enum class TaskStatus {
    TODO,
    IN_PROGRESS,
    COMPLETED,
    CANCELLED
}
