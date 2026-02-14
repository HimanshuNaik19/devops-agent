# DevOps Agent CLI 🚀

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-Enabled-green)
![Gemini](https://img.shields.io/badge/AI-Gemini%202.5%20Flash-orange)

**DevOps Agent** is an intelligent CLI tool powered by **Google Gemini 2.5 Flash** and **LangChain**. It acts as your AI DevOps assistant, capable of diagnosing logs, managing Docker deployments, and suggesting configuration optimizations.

## 🌟 Features

-   **🔍 Diagnose**: Analyze complex error logs to identify root causes and suggested fixes using Agentic AI.
-   **🚀 Deploy**: Seamlessly interact with Docker to manage containers and deployments.
-   **⚡ Optimize**: AI-driven suggestions for improving configuration files (Dockerfile, Kubernetes manifests, etc.).

## 🛠️ Tech Stack

-   **Python 3.10+**
-   **LangChain** (Orchestration)
-   **Google Generative AI** (Gemini 2.5 Flash)
-   **Typer** (CLI Framework)
-   **Docker SDK**

## 📥 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/devops-agent.git
    cd devops-agent
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -e .
    ```

4.  **Configuration**:
    Create a `.env` file in the root directory and add your Google API Key:
    ```bash
    cp .env.example .env
    ```
    Content of `.env`:
    ```env
    GOOGLE_API_KEY=your_google_api_key_here
    ```

## 📖 Usage & Showcase

### 1. Diagnose Information from Logs
Feed error logs to the agent and get an instant analysis.

**Command:**
```bash
devops-agent diagnose log demo_error.log
```

**Output:**
> "The logs indicate a `ConnectionError` with the message "Failed to connect to database at localhost:5432. Connection refused." This error specifically means the application failed to establish a TCP connection to the PostgreSQL database server running on the local machine..."

### 2. Deploy & Manage Containers
Interact with your local Docker daemon.

**Command:**
```bash
devops-agent deploy list-containers
```

**Output:**
```
fb2e688973b3: jenkins-docker (running)
f357ec899076: jenkins-server (running)
```

### 3. Optimize Configurations
Get AI-powered suggestions for your config files.

**Command:**
```bash
devops-agent optimize config Dockerfile
```

**Output:**
> "Here are some optimizations for your Dockerfile:
> *   **Pin the base image version:** `FROM python:3.8-slim-buster` instead of just `python:3.8` for smaller image size and reproducibility.
> *   **Use a non-root user:** Create and switch to a non-root user for security..."

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
