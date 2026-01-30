# DevContainer Setup

This project includes a complete DevContainer configuration for a consistent development environment across all platforms.

## What's Included

- **Java 21 LTS** - OpenJDK 21 with Gradle 8.11.1
- **Node.js 20 LTS** - Latest LTS version with npm
- **VS Code Extensions** - Pre-configured for Kotlin, Java, TypeScript, React, and testing
- **Port Forwarding** - Automatic forwarding for backend (8080) and frontend (3000)
- **Auto-setup** - Dependencies installed automatically on container creation

## Prerequisites

- [Visual Studio Code](https://code.visualstudio.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- [Dev Containers Extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

## Getting Started

### Option 1: Using VS Code (Recommended)

1. Install prerequisites listed above
2. Open this project folder in VS Code
3. When prompted, click "Reopen in Container"
   - Or press `F1` and select "Dev Containers: Reopen in Container"
4. Wait for the container to build and dependencies to install (~5-10 minutes first time)
5. Once ready, you'll see "✨ Development environment is ready!" in the terminal

### Option 2: Using Command Palette

1. Press `F1` or `Cmd/Ctrl + Shift + P`
2. Type "Dev Containers: Open Folder in Container"
3. Select this project folder
4. Wait for setup to complete

## What Happens During Setup

The devcontainer will automatically:

1. **Build Container** - Creates a development container with Java 21 and Node 20
2. **Install Frontend Dependencies** - Runs `npm install` in the frontend directory
3. **Install Playwright** - Installs Chromium for E2E testing
4. **Build Backend** - Compiles the backend project with Gradle
5. **Configure VS Code** - Installs and configures all recommended extensions

## Running the Application

Once the container is ready:

### Start Backend
```bash
cd backend
./gradlew bootRun
```
Backend will be available at http://localhost:8080

### Start Frontend
```bash
cd frontend
npm run dev
```
Frontend will be available at http://localhost:3000

## Running Tests

### Backend Tests
```bash
cd backend
./gradlew test                 # All tests
./gradlew unitTest             # Unit tests only
./gradlew integrationTest      # Integration tests only
./gradlew jacocoTestReport     # Generate coverage report
```

### Frontend Tests
```bash
cd frontend
npm test                       # All Jest tests
npm run test:unit             # Unit tests only
npm run test:integration      # Integration tests only
npm run test:e2e              # E2E tests with Playwright
npm run test:coverage         # Generate coverage report
```

## Installed VS Code Extensions

The devcontainer includes these extensions:

### Java/Kotlin Development
- Kotlin Language Support
- Java Extension Pack
- Spring Boot Tools
- Spring Boot Dashboard

### TypeScript/React Development
- ESLint
- Prettier
- ES7 React/Redux/GraphQL snippets

### Testing
- Jest Runner
- Playwright Test for VS Code

### General
- GitLens
- Docker
- YAML

## Ports

The following ports are automatically forwarded:

| Port | Service | URL |
|------|---------|-----|
| 8080 | Backend API | http://localhost:8080 |
| 3000 | Frontend | http://localhost:3000 |

## Customization

### Modify Extensions

Edit `.devcontainer/devcontainer.json` and add/remove extensions in the `customizations.vscode.extensions` array.

### Change Java/Node Versions

Edit `.devcontainer/devcontainer.json` and modify the version in the `features` section:

```json
"ghcr.io/devcontainers/features/java:1": {
  "version": "21"  // Change to 17, 21, etc.
},
"ghcr.io/devcontainers/features/node:1": {
  "version": "20"  // Change to 18, 20, 22, etc.
}
```

### Add Dependencies

Edit `.devcontainer/post-create.sh` to add custom setup commands.

## Troubleshooting

### Container won't build
- Ensure Docker Desktop is running
- Check Docker has enough resources (4GB RAM minimum, 8GB recommended)
- Try: Dev Containers: Rebuild Container

### Dependencies not installed
- Check the terminal output for errors
- Manually run: `bash .devcontainer/post-create.sh`

### Extensions not working
- Reload VS Code: `F1` → "Developer: Reload Window"
- Reinstall extensions: `F1` → "Dev Containers: Rebuild Container"

### Port conflicts
- Stop any local services running on ports 8080 or 3000
- Or modify port forwarding in `devcontainer.json`

## Benefits of Using DevContainer

✅ **Consistent Environment** - Same setup for all team members
✅ **No Local Installation** - Java and Node isolated in container
✅ **Quick Onboarding** - New team members ready in minutes
✅ **Clean Host System** - Development tools don't clutter your machine
✅ **Cross-Platform** - Works on Windows, Mac, and Linux
✅ **Version Locked** - Everyone uses the same tool versions

## Resources

- [VS Code Dev Containers Documentation](https://code.visualstudio.com/docs/devcontainers/containers)
- [Dev Container Features](https://containers.dev/features)
- [Dev Container Specification](https://containers.dev/)
