import typer
from devops_agent.utils import get_llm
from langchain_core.prompts import PromptTemplate

app = typer.Typer()

@app.callback()
def callback():
    """
    Diagnose issues from logs.
    """
    pass

@app.command()
def log(log_file: str):
    """
    Analyze logs and identify root causes.
    """
    try:
        with open(log_file, 'r') as f:
            logs = f.read()
        
        llm = get_llm()
        template = """
        Analyze the following logs and identify the root cause of any errors.
        Provide actionable suggestions to fix the issues.
        
        Logs:
        {logs}
        """
        prompt = PromptTemplate(template=template, input_variables=["logs"])
        chain = prompt | llm
        response = chain.invoke({"logs": logs})
        print(response.content)
    except FileNotFoundError:
        typer.echo(f"Error: Log file '{log_file}' not found.")
    except Exception as e:
        typer.echo(f"An error occurred: {str(e)}")
