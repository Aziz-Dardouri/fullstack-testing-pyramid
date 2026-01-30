# Base image with Ubuntu
FROM mcr.microsoft.com/devcontainers/base:ubuntu

# Install basic dependencies
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends \
    curl \
    wget \
    git \
    ca-certificates \
    gnupg \
    build-essential \
    && apt-get clean -y && rm -rf /var/lib/apt/lists/*

# Install Playwright system dependencies for running browsers
# These are required for E2E testing with Playwright
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
&& apt-get -y install --no-install-recommends \
    libxcursor1 \
    libgtk-3-0t64 \
    libpangocairo-1.0-0 \
    libcairo-gobject2 \                        
    libgdk-pixbuf-2.0-0 \
    && apt-get clean -y && rm -rf /var/lib/apt/lists/*
# The Java and Node features will be installed by devcontainer.json
# This keeps the Dockerfile simple and maintainable
