/**
 * Task type definitions
 * Students should ensure components using these types are properly tested
 */

export enum TaskStatus {
  TODO = 'TODO',
  IN_PROGRESS = 'IN_PROGRESS',
  COMPLETED = 'COMPLETED',
  CANCELLED = 'CANCELLED',
}

export interface Task {
  id?: number
  title: string
  description?: string
  status: TaskStatus
  priority: number
  createdAt?: string
  updatedAt?: string
  dueDate?: string
}

export interface CreateTaskRequest {
  title: string
  description?: string
  priority: number
  dueDate?: string
}

export interface UpdateTaskRequest {
  title: string
  description?: string
  status: TaskStatus
  priority: number
  dueDate?: string
}
