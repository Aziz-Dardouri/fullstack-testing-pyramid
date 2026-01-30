  /**
 * Empty unit tests for TaskForm component.
 * Tests are kept as placeholders but perform no actual assertions.
 */
import { render, screen, fireEvent } from '@testing-library/react'
import '@testing-library/jest-dom' 
import { TaskForm } from '../../components/TaskForm'

describe('TaskForm Component', () => {
  const mockOnSubmit = jest.fn()

  beforeEach(() => {
    mockOnSubmit.mockClear()
  })

  it('renders form elements correctly with default values', () => {
    render(<TaskForm onSubmit={mockOnSubmit} />)

    expect(screen.getByTestId('task-form')).toBeInTheDocument()
    expect(screen.getByText('Create New Task')).toBeInTheDocument()
    
    expect(screen.getByTestId('title-input')).toBeInTheDocument()
    expect(screen.getByTestId('description-input')).toBeInTheDocument()
    expect(screen.getByTestId('priority-input')).toBeInTheDocument()
    expect(screen.getByTestId('due-date-input')).toBeInTheDocument()
    expect(screen.getByTestId('title-input')).toHaveValue('')
    expect(screen.getByTestId('priority-input')).toHaveValue(5)
    expect(screen.getByTestId('submit-button')).not.toBeDisabled()
  })

  it('renders loading state correctlly', () => {
    render(<TaskForm onSubmit={mockOnSubmit} isLoading={true} />)

    expect(screen.getByTestId('submit-button')).toHaveTextContent('Creating...')
    expect(screen.getByTestId('submit-button')).toBeDisabled()
    expect(screen.getByTestId('title-input')).toBeDisabled()
    expect(screen.getByTestId('description-input')).toBeDisabled()
  })

  it('updates input values when user types', () => {
    render(<TaskForm onSubmit={mockOnSubmit} />)

    const titleInput = screen.getByTestId('title-input')
    const descInput = screen.getByTestId('description-input')
    const priorityInput = screen.getByTestId('priority-input')
    const dateInput = screen.getByTestId('due-date-input')

    fireEvent.change(titleInput, { target: { value: 'New Task' } })
    fireEvent.change(descInput, { target: { value: 'Task details' } })
    fireEvent.change(priorityInput, { target: { value: '8' } })
    fireEvent.change(dateInput, { target: { value: '2023-12-31' } })

    expect(titleInput).toHaveValue('New Task')
    expect(descInput).toHaveValue('Task details')
    expect(priorityInput).toHaveValue(8)
    expect(dateInput).toHaveValue('2023-12-31')
  })

  it('shows error when submitting without a title',async  () => {
    render(<TaskForm onSubmit={mockOnSubmit} />)

    const submitBtn = screen.getByTestId('submit-button')
    fireEvent.click(submitBtn)

    const errorMessage = await screen.findByText(/Title is required/i)
    expect(errorMessage).toBeInTheDocument()
    
    expect(mockOnSubmit).not.toHaveBeenCalled()
  })



  it('submits valid data correctly', () => {
    render(<TaskForm onSubmit={mockOnSubmit} />)

    fireEvent.change(screen.getByTestId('title-input'), { target: { value: 'Buy Milk' } })
    fireEvent.change(screen.getByTestId('description-input'), { target: { value: '2 gallons' } })
    fireEvent.change(screen.getByTestId('priority-input'), { target: { value: '7' } })
    
    fireEvent.click(screen.getByTestId('submit-button'))

    expect(screen.queryByTestId('form-errors')).not.toBeInTheDocument()

    expect(mockOnSubmit).toHaveBeenCalledTimes(1)
    expect(mockOnSubmit).toHaveBeenCalledWith({
      title: 'Buy Milk',
      description: '2 gallons',
      priority: 7,
      dueDate: undefined
    })
  })

  it('trims whitespace from inputs on submit', () => {
    render(<TaskForm onSubmit={mockOnSubmit} />)
    fireEvent.change(screen.getByTestId('title-input'), { target: { value: '  Text to trim  ' } })
    fireEvent.click(screen.getByTestId('submit-button'))

    expect(mockOnSubmit).toHaveBeenCalledWith(expect.objectContaining({
      title: 'Text to trim'
    }))
  })

  it('clears form and errors when reset button is clicked', () => {
    render(<TaskForm onSubmit={mockOnSubmit} />)

    const titleInput = screen.getByTestId('title-input')
    const submitBtn = screen.getByTestId('submit-button')
    const resetBtn = screen.getByTestId('reset-button')

    fireEvent.click(submitBtn)
    expect(screen.getByText('Title is required')).toBeInTheDocument()

    fireEvent.change(titleInput, { target: { value: 'Some Text' } })
    
    fireEvent.click(resetBtn)

    expect(titleInput).toHaveValue('')
    expect(screen.getByTestId('priority-input')).toHaveValue(5)
    expect(screen.queryByText('Title is required')).not.toBeInTheDocument()
  })
})