/**
 * Empty integration tests for App component.
 * Tests are kept as placeholders but perform no actual assertions.
 */
import { render, screen, waitFor, fireEvent } from '@testing-library/react'
import axios from 'axios'
import { Task, TaskStatus } from '../../types/Task'

jest.mock('axios')
const mockedAxios = axios as jest.Mocked<typeof axios>

mockedAxios.create.mockReturnValue(mockedAxios)
import App from '../../App'

const task1: Task = {
  id: 1,
  title: 'Task 1',
  description: '1',
  status: TaskStatus.TODO,
  priority: 5,
  createdAt: '2023-01-01',
}

const task2: Task = {
  id: 2,
  title: 'Task 2',
  description: '2',
  status: TaskStatus.IN_PROGRESS,
  priority: 8,
  createdAt: '2023-01-02',
}


describe('App Integration', () => {
  beforeEach(() => {
    // Empty setup
    jest.resetAllMocks()
    mockedAxios.create.mockReturnValue(mockedAxios)

  })

  it('should load and display tasks on mount', async () => {
    mockedAxios.get.mockResolvedValueOnce({ data: [task1, task2] })
    render(<App />)

    expect(screen.getByTestId('loading')).toBeInTheDocument()

  await waitFor(() => {
    expect(screen.getByText('Task 1')).toBeInTheDocument()
    expect(screen.getByText('Task 2')).toBeInTheDocument()
  })
    
    expect(screen.queryByTestId('loading')).not.toBeInTheDocument()
  })

  it('should create a task and then refresh the list', async () => {
    mockedAxios.get.mockResolvedValueOnce({ data: [] })
    render(<App />)
    await waitFor(() => expect(screen.queryByTestId('loading')).not.toBeInTheDocument())

    mockedAxios.post.mockResolvedValueOnce({ data: task1 })
    mockedAxios.get.mockResolvedValueOnce({ data: [task1] })

    fireEvent.change(screen.getByTestId('title-input'), { target: { value: 'Task 1' } })
    fireEvent.click(screen.getByTestId('submit-button'))

    await waitFor(() => {
      expect(mockedAxios.post).toHaveBeenCalledWith('/tasks', expect.anything())
      expect(mockedAxios.get).toHaveBeenCalledTimes(2) 
    })

    expect(screen.getByText('Task 1')).toBeInTheDocument()
  })

  it('should delete a task and then refresh the list', async () => {
    mockedAxios.get.mockResolvedValueOnce({ data: [task1] })
    render(<App />)
    await waitFor(() => expect(screen.getByText('Task 1')).toBeInTheDocument())
    mockedAxios.delete.mockResolvedValueOnce({ data: {} })
    mockedAxios.get.mockResolvedValueOnce({ data: [] })

    fireEvent.click(screen.getByTestId('delete-btn-1'))

    await waitFor(() => {
      expect(mockedAxios.delete).toHaveBeenCalledWith('/tasks/1')
      expect(mockedAxios.get).toHaveBeenCalledTimes(2)
    })
    expect(screen.queryByText('Task 1')).not.toBeInTheDocument()
  })

  it('should complete a task and refresh the list', async () => {
    mockedAxios.get.mockResolvedValueOnce({ data: [task1] })
    render(<App />)
    await waitFor(() => expect(screen.getByText('Task 1')).toBeInTheDocument())
    mockedAxios.post.mockResolvedValueOnce({ data: { ...task1, status: TaskStatus.COMPLETED } })
    mockedAxios.get.mockResolvedValueOnce({ 
      data: [{ ...task1, status: TaskStatus.COMPLETED }] 
    })

    fireEvent.click(screen.getByTestId('complete-btn-1'))
    await waitFor(() => {
      expect(mockedAxios.post).toHaveBeenCalledWith('/tasks/1/complete')

    expect(screen.getByText('COMPLETED')).toBeInTheDocument()
    })
  })

  it('should filter task by status', async () => {
    mockedAxios.get.mockResolvedValueOnce({ data: [task1, task2] })
    render(<App />)
    await waitFor(() => expect(screen.getByText('Task 1')).toBeInTheDocument())
    mockedAxios.get.mockResolvedValueOnce({ data: [task2] })
    fireEvent.change(screen.getByTestId('status-filter'), { 
      target: { value: TaskStatus.IN_PROGRESS } 
    })

    await waitFor(() => {
      expect(screen.getByText('Task 2')).toBeInTheDocument()
      expect(screen.queryByText('Task 1')).not.toBeInTheDocument()
    })
    })

  it('should handle errors gracefully', async () => {
    mockedAxios.get.mockRejectedValueOnce(new Error('Server Error'))
    render(<App />)
    await waitFor(() => {
      expect(screen.getByTestId('error-banner')).toHaveTextContent('Failed to load tasks')
    })
    expect(screen.queryByTestId('loading')).not.toBeInTheDocument()
  })
})