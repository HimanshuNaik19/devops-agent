import typer
from dotenv import load_dotenv
import os
from devops_agent.commands import diagnose, deploy, optimize

load_dotenv()

app = typer.Typer(help="DevOps Agent CLI - AI-powered DevOps Assistant")

app.add_typer(diagnose.app, name="diagnose")
app.add_typer(deploy.app, name="deploy")
app.add_typer(optimize.app, name="optimize")

if __name__ == "__main__":
    app()
