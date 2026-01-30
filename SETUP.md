# Quick Setup Guide

Follow these steps to get the project running.

## Setup Options

### Option 1: DevContainer (Easiest)

If you have VS Code and Docker Desktop:

1. Install [VS Code](https://code.visualstudio.com/)
2. Install [Docker Desktop](https://www.docker.com/products/docker-desktop)
3. Install the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
4. Open this project folder in VS Code
5. Click "Reopen in Container" when prompted
6. Wait ~5-10 minutes for setup (first time only)
7. Done! Everything is configured and ready

See [.devcontainer/README.md](.devcontainer/README.md) for more details.

### Option 2: Local Installation

## Prerequisites

1. **Java 21 LTS or newer**
   ```bash
   java -version
   ```
   Download and install from [Adoptium](https://adoptium.net/) (recommended) or your package manager:
   - **Windows**: Download installer from Adoptium or use `winget install EclipseAdoptium.Temurin.21`
   - **Linux**: Use your package manager (apt, yum, etc.) or download from Adoptium
   - **macOS**: Download from Adoptium or use Homebrew `brew install openjdk@21`

2. **Node.js 18.x or higher**
   ```bash
   node --version
   ```
   Download and install from [nodejs.org](https://nodejs.org/) or your package manager:
   - **Windows**: Download installer from nodejs.org or use `winget install OpenJS.NodeJS.LTS`
   - **Linux**: Use your package manager or NodeSource repositories
   - **macOS**: Download from nodejs.org or use Homebrew `brew install node`

3. **Gradle** (optional, wrapper included)
   - The project includes Gradle wrapper (`gradlew`), so Gradle installation is optional
   - If you want to install it system-wide, visit [gradle.org](https://gradle.org/install/)

## Backend Setup

1. Open a terminal and navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Build the project (skip tests since none exist yet):
   ```bash
   # On Linux/macOS
   ./gradlew build -x test

   # On Windows
   gradlew.bat build -x test
   ```

3. Run the application:
   ```bash
   # On Linux/macOS
   ./gradlew bootRun

   # On Windows
   gradlew.bat bootRun
   ```

4. Verify it's running:
   - Open http://localhost:8080/api/tasks in your browser
   - You should see an empty array `[]`

5. Keep this terminal running and open a new one for the frontend

## Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```
   This may take a few minutes the first time.

3. Start the development server:
   ```bash
   npm run dev
   ```

4. Open your browser to http://localhost:3000

5. You should see the Task Manager application!

## Verify Everything Works

1. Try creating a task:
   - Fill in the title: "Test Task"
   - Set priority: 5
   - Click "Create Task"
   - The task should appear in the list

2. Try completing a task:
   - Click the "Complete" button
   - The task status should change to "COMPLETED"

3. Try deleting a task:
   - Click the "Delete" button
   - The task should disappear

If everything works, you're ready to start writing tests! 🎉

## Troubleshooting

### Backend won't start

**"Port 8080 already in use"**
- Stop any application using port 8080
- **Windows**: Use Task Manager or run `netstat -ano | findstr :8080` to find the process
- **Linux/macOS**: Run `lsof -ti:8080 | xargs kill -9` or use Activity Monitor

**"Java version error"**
- Make sure you have Java 21 or newer installed
- Check with: `java -version`
- The project targets Java 21 bytecode but can run on Java 25

**"Gradle error"**
```bash
# Clean and rebuild (Linux/macOS)
./gradlew clean build -x test

# Clean and rebuild (Windows)
gradlew.bat clean build -x test
```

### Frontend won't start

**"Port 3000 already in use"**
- Stop any application using port 3000
- **Windows**: Use Task Manager or run `netstat -ano | findstr :3000` to find the process
- **Linux/macOS**: Run `lsof -ti:3000 | xargs kill -9` or use Activity Monitor

**"Module not found" errors**
```bash
# Delete and reinstall
rm -rf node_modules package-lock.json  # Linux/macOS
# Or manually delete node_modules folder on Windows
npm install
```

**"Cannot connect to backend"**
- Make sure the backend is running on port 8080
- Check the browser console for errors

## Next Steps

Once everything is running:

1. Read the main [README.md](README.md) for complete documentation
2. Explore the backend code in `backend/src/main/kotlin/`
3. Explore the frontend code in `frontend/src/`
4. Read the testing guides in:
   - `backend/src/test/kotlin/com/sqdevops/unit/README.md`
   - `backend/src/test/kotlin/com/sqdevops/integration/README.md`
   - `frontend/src/__tests__/unit/README.md`
   - `frontend/src/__tests__/integration/README.md`
   - `frontend/e2e-tests/README.md`
5. Start writing your tests!

## Quick Test Commands

Once you start writing tests:

```bash
# Backend (Linux/macOS)
cd backend
./gradlew test                    # Run all tests
./gradlew unitTest               # Run unit tests only
./gradlew integrationTest        # Run integration tests only
./gradlew jacocoTestReport       # Generate coverage report

# Backend (Windows)
cd backend
gradlew.bat test                 # Run all tests
gradlew.bat unitTest            # Run unit tests only
gradlew.bat integrationTest     # Run integration tests only
gradlew.bat jacocoTestReport    # Generate coverage report

# Frontend (All platforms)
cd frontend
npm test                      # Run all tests
npm run test:unit            # Run unit tests only
npm run test:integration     # Run integration tests only
npm run test:e2e             # Run E2E tests
npm run test:coverage        # Generate coverage report
```
