import axios from 'axios'
import { Task, CreateTaskRequest, UpdateTaskRequest, TaskStatus } from '../types/Task'

/**
 * Task API Service
 * Students should write unit tests for:
 * - API call logic
 * - Error handling
 * - Data transformation
 *
 * Students should write integration tests for:
 * - API integration with mocked axios
 * - Response handling
 */

const API_BASE_URL = 'http://localhost:8080/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

/**
 * TODO: Students should write unit tests for getAllTasks
 * - Test successful response
 * - Test error handling
 */
export const getAllTasks = async (): Promise<Task[]> => {
  const response = await api.get<Task[]>('/tasks')
  return response.data
}

/**
 * TODO: Students should write unit tests for getTaskById
 * - Test successful response
 * - Test 404 error
 */
export const getTaskById = async (id: number): Promise<Task> => {
  const response = await api.get<Task>(`/tasks/${id}`)
  return response.data
}

/**
 * TODO: Students should write unit tests for createTask
 * - Test successful creation
 * - Test validation errors
 */
export const createTask = async (task: CreateTaskRequest): Promise<Task> => {
  const response = await api.post<Task>('/tasks', {
    ...task,
    status: TaskStatus.TODO,
    createdAt: new Date().toISOString(),
  })
  return response.data
}

/**
 * TODO: Students should write unit tests for updateTask
 * - Test successful update
 * - Test 404 error
 */
export const updateTask = async (id: number, task: UpdateTaskRequest): Promise<Task> => {
  const response = await api.put<Task>(`/tasks/${id}`, task)
  return response.data
}

/**
 * TODO: Students should write unit tests for deleteTask
 * - Test successful deletion
 * - Test 404 error
 */
export const deleteTask = async (id: number): Promise<void> => {
  await api.delete(`/tasks/${id}`)
}

/**
 * TODO: Students should write unit tests for getTasksByStatus
 */
export const getTasksByStatus = async (status: TaskStatus): Promise<Task[]> => {
  const response = await api.get<Task[]>(`/tasks/status/${status}`)
  return response.data
}

/**
 * TODO: Students should write unit tests for getHighPriorityTasks
 */
export const getHighPriorityTasks = async (): Promise<Task[]> => {
  const response = await api.get<Task[]>('/tasks/high-priority')
  return response.data
}

/**
 * TODO: Students should write unit tests for getOverdueTasks
 */
export const getOverdueTasks = async (): Promise<Task[]> => {
  const response = await api.get<Task[]>('/tasks/overdue')
  return response.data
}

/**
 * TODO: Students should write unit tests for completeTask
 * - Test successful completion
 * - Test state change
 */
export const completeTask = async (id: number): Promise<Task> => {
  const response = await api.post<Task>(`/tasks/${id}/complete`)
  return response.data
}
