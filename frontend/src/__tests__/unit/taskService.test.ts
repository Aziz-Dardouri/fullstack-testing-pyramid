/**
 * Empty unit tests for taskService.
 * Tests are kept as placeholders but perform no actual assertions.
 */

import axios from 'axios'
import { 
  getAllTasks, 
  getTaskById, 
  createTask, 
  updateTask, 
  deleteTask, 
  getTasksByStatus, 
  getHighPriorityTasks, 
  getOverdueTasks, 
  completeTask 
} from '../../services/taskService'
import { Task, TaskStatus, CreateTaskRequest, UpdateTaskRequest } from '../../types/Task'

jest.mock('axios', () => {
  const mApi = {
    get: jest.fn(),
    post: jest.fn(),
    put: jest.fn(),
    delete: jest.fn(),
  }
  return {
    __esModule: true,
    default: {
      create: jest.fn(() => mApi),
    },
    create: jest.fn(() => mApi),
  }
})

const mockTasks: Task[] = [
  { id: 1, title: 'Task 1', status: TaskStatus.TODO, priority: 5 },
  { id: 2, title: 'Task 2', status: TaskStatus.COMPLETED, priority: 10 },
]

describe('taskService', () => {
    let mockApi: any

  beforeAll(() => {
    const mockedAxiosCreate = axios.create as jest.Mock
    mockApi = mockedAxiosCreate.mock.results[0].value
  })

  beforeEach(() => {
    jest.clearAllMocks()
  })

  describe('getAllTasks', () => {
    it('should return all tasks successfully', async () => {
      mockApi.get.mockResolvedValue({ data: mockTasks })
      const result = await getAllTasks()

      expect(mockApi.get).toHaveBeenCalledWith('/tasks')
      expect(result).toEqual(mockTasks)
    })

    it('should handle errors', async () => {
      const errorMessage = 'Network Error'
      mockApi.get.mockRejectedValue(new Error(errorMessage))

      await expect(getAllTasks()).rejects.toThrow(errorMessage)
    })
  })

  describe('getTaskById', () => {
    it('should fetch a single task by ID', async () => {
      const mockTask = mockTasks[0]
      mockApi.get.mockResolvedValue({ data: mockTask })

      const result = await getTaskById(1)
      expect(mockApi.get).toHaveBeenCalledWith('/tasks/1')
      expect(result).toEqual(mockTask)
    })

    it('should handle 404 errors', async () => {
      mockApi.get.mockRejectedValue({ response: { status: 404 } })

      await expect(getTaskById(999)).rejects.toEqual({ response: { status: 404 } })
    })
  })

  describe('createTask', () => {
    it('should create a task and transform data', async () => {
      const newTaskRequest: CreateTaskRequest = { 
        title: 'New Task', 
        priority: 5 
      }
      
      const createdTask = { ...newTaskRequest, id: 3, status: TaskStatus.TODO }
      mockApi.post.mockResolvedValue({ data: createdTask })

      const result = await createTask(newTaskRequest)

      expect(result).toEqual(createdTask)

      expect(mockApi.post).toHaveBeenCalledWith('/tasks', expect.objectContaining({
        title: 'New Task',
        priority: 5,
        status: TaskStatus.TODO,
        createdAt: expect.any(String)
      }))
    })
    it('should handle validation errors', async () => {
      const invalidRequest: CreateTaskRequest = { title: '', priority: 5 }
      const errorResponse = { response: { status: 400, data: 'Title is required' } }
      
      mockApi.post.mockRejectedValue(errorResponse)

      await expect(createTask(invalidRequest)).rejects.toEqual(errorResponse)
    })
  })

  describe('updateTask', () => {
    it('should update a task successfully', async () => {
      const updateRequest: UpdateTaskRequest = {
        title: 'Updated Title',
        status: TaskStatus.IN_PROGRESS,
        priority: 8
      }
      const updatedResponse = { id: 1, ...updateRequest }

      mockApi.put.mockResolvedValue({ data: updatedResponse })

      const result = await updateTask(1, updateRequest)
      expect(mockApi.put).toHaveBeenCalledWith('/tasks/1', updateRequest)
      expect(result).toEqual(updatedResponse)
    })
    it('should handle 404 errors when updating a task that doesnt exist', async () => {
      const updateRequest: UpdateTaskRequest = {
        title: 'Updated Title',
        status: TaskStatus.IN_PROGRESS,
        priority: 8
      }
      const errorResponse = { response: { status: 404 } }
      
      mockApi.put.mockRejectedValue(errorResponse)
      await expect(updateTask(999, updateRequest)).rejects.toEqual(errorResponse)
    })
  })

  describe('deleteTask', () => {
    it('should delete a task successfully', async () => {
      mockApi.delete.mockResolvedValue({ data: {} })
      await deleteTask(1)

      expect(mockApi.delete).toHaveBeenCalledWith('/tasks/1')
    })
  })

  describe('getTasksByStatus', () => {
    it('should fetch tasks filtered by status', async () => {
      const todoTasks = [mockTasks[0]]
      mockApi.get.mockResolvedValue({ data: todoTasks })

      const result = await getTasksByStatus(TaskStatus.TODO)
      expect(mockApi.get).toHaveBeenCalledWith(`/tasks/status/${TaskStatus.TODO}`)
      expect(result).toEqual(todoTasks)
    })
  })

  describe('getHighPriorityTasks', () => {
    it('should fetch high priority tasks', async () => {
      mockApi.get.mockResolvedValue({ data: [mockTasks[1]] })

      const result = await getHighPriorityTasks()

      expect(mockApi.get).toHaveBeenCalledWith('/tasks/high-priority')
      expect(result).toHaveLength(1)
    })
  })

  describe('getOverdueTasks', () => {
    it('should fetch overdue tasks', async () => {
      mockApi.get.mockResolvedValue({ data: [] })

      await getOverdueTasks()
      expect(mockApi.get).toHaveBeenCalledWith('/tasks/overdue')
    })
  })

  describe('completeTask', () => {
    it('should mark a task as complete', async () => {
      const completedTask = { ...mockTasks[0], status: TaskStatus.COMPLETED }
      mockApi.post.mockResolvedValue({ data: completedTask })
      const result = await completeTask(1)

      expect(mockApi.post).toHaveBeenCalledWith('/tasks/1/complete')
      expect(result.status).toBe(TaskStatus.COMPLETED)
    })
  })
})