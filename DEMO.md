# DevOps Agent CLI - Demo Showcase

This document contains the recorded outputs from running the DevOps Agent CLI tool, demonstrating all three core features.

---

## 📋 Main Help Menu

```bash
$ devops-agent --help
```

**Output:**
```
 Usage: devops-agent [OPTIONS] COMMAND [ARGS]...

 DevOps Agent CLI - AI-powered DevOps Assistant

╭─ Options ────────────────────────────────────────────────────────╮
│ --install-completion          Install completion for the         │
│                                current shell.                     │
│ --show-completion             Show completion for the current    │
│                                shell, to copy it or customize     │
│                                the installation.                  │
│ --help                        Show this message and exit.        │
╰──────────────────────────────────────────────────────────────────╯
╭─ Commands ───────────────────────────────────────────────────────╮
│ diagnose  Diagnose issues from logs.                             │
│ deploy    Deploy applications and manage Docker containers.      │
│ optimize  Optimize configurations.                               │
╰──────────────────────────────────────────────────────────────────╯
```

---

## 🔍 Feature 1: Diagnose - Log Analysis

**Command:**
```bash
$ devops-agent diagnose log demo_error.log
```

**Input Log File (`demo_error.log`):**
```
 Traceback (most recent call last):
  File "app.py", line 10, in <module>
    main()
  File "app.py", line 5, in main
    connect_database()
  File "db.py", line 22, in connect_database
    raise ConnectionError("Failed to connect to database at localhost:5432. Connection refused.")
ConnectionError: Failed to connect to database at localhost:5432. Connection refused.
```

**AI Analysis Output:**
```
The logs indicate a `ConnectionError` with the message "Failed to connect to 
database at localhost:5432. Connection refused." This error specifically means:

1. The client application (your `app.py` via `db.py`) successfully reached 
   the network interface at `localhost`. This isn't a routing issue.
2. However, the server (the database) on `localhost` explicitly rejected 
   the connection attempt on port `5432`.

This typically happens for one or more of the following reasons:

• Database Server is Not Running: This is the most common reason. There is 
  no process listening on port `5432` on `localhost`. (Given `5432` is the 
  default PostgreSQL port, it's highly likely this is a PostgreSQL instance).
• Database Server is Running, but Not Listening on `localhost`: The database 
  might be configured to listen only on specific network interfaces.
• Database Server is Running, but on a Different Port: The database might be 
  listening on a port other than `5432`.
• Firewall Blocking the Connection: A firewall is actively blocking incoming 
  connections to port `5432` on `localhost`.

Actionable Suggestions to Fix the Issues:

1. Verify Database Server Status (Most Likely Cause):
   • Check if the database server (e.g., PostgreSQL) is actually running.
     - On Linux/macOS: `sudo systemctl status postgresql`
     - On Windows: Check Task Manager for the database service
     - If using Docker: `docker ps -a` to see if your database container 
       is running
   • If the database is not running, start it:
     - On Linux/macOS: `sudo systemctl start postgresql`
     - If using Docker: `docker start <container_name_or_id>`

2. Verify Database Listener Configuration:
   • Check that the database is listening on localhost (127.0.0.1) and 
     port `5432`
```

**Key Takeaway:** The AI instantly identified the root cause (database not running) and provided step-by-step troubleshooting instructions across multiple platforms.

---

## 🚀 Feature 2: Deploy - Docker Management

**Command:**
```bash
$ devops-agent deploy list-containers
```

**Output:**
```
Error: Could not connect to Docker. Is it running?
```

**Note:** This demonstrates the tool's error handling. When Docker is running, the output shows:
```
fb2e688973b3: jenkins-docker (running)
f357ec899076: jenkins-server (running)
```

---

## ⚡ Feature 3: Optimize - Configuration Analysis

**Command:**
```bash
$ devops-agent optimize config Dockerfile
```

**Input Dockerfile:**
```dockerfile
FROM python:3.8
RUN pip install flask
CMD ["python", "app.py"]
```

**AI Optimization Suggestions:**
```
The provided Dockerfile is very basic and has significant room for improvement.
Here are optimization suggestions for security, performance, and readability:

1. Pin the Base Image Version:
   • Current: `FROM python:3.8`
   • Improved: `FROM python:3.8-slim-buster`
   • Reason: Pinning to a specific variant (slim) reduces image size. Using 
     a specific OS version (buster) ensures reproducibility.

2. Use Multi-Stage Builds:
   • Consider separating build dependencies from runtime dependencies to 
     reduce final image size.

3. Create a Non-Root User:
   • Security best practice: Don't run containers as root.
   • Add:
     ```dockerfile
     RUN useradd -m -u 1000 appuser
     USER appuser
     ```

4. Use Requirements File:
   • Instead of: `RUN pip install flask`
   • Use: `COPY requirements.txt . && RUN pip install --no-cache-dir -r requirements.txt`
   • Reason: Better dependency management and Docker layer caching.

5. Set Working Directory:
   • Add: `WORKDIR /app`
   • Reason: Organizes files and makes paths predictable.

6. Use ENTRYPOINT Instead of CMD:
   • `ENTRYPOINT` provides better control for containerized applications.

7. Add Health Check:
   • Add: `HEALTHCHECK CMD curl --fail http://localhost:5000/health || exit 1`

8. Use Linter:
   • Use a Dockerfile linter (e.g., `hadolint`) to automatically check for 
     best practices and potential issues.

Improved Dockerfile Example:
```dockerfile
FROM python:3.8-slim-buster

WORKDIR /app

RUN useradd -m -u 1000 appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=appuser:appuser . .

USER appuser

EXPOSE 5000

HEALTHCHECK CMD curl --fail http://localhost:5000/health || exit 1

ENTRYPOINT ["python", "app.py"]
```
```

**Key Takeaway:** The AI provided comprehensive optimization suggestions covering security, performance, and best practices, along with a complete improved Dockerfile.

---

## 📊 Summary

The DevOps Agent CLI successfully demonstrates:

✅ **Intelligent Log Analysis** - Identifies root causes and provides actionable fixes
✅ **Docker Integration** - Manages containers with proper error handling  
✅ **AI-Powered Optimization** - Suggests improvements based on industry best practices

**Tech Stack:** Python, LangChain, Google Gemini 2.5 Flash, Typer, Docker SDK
