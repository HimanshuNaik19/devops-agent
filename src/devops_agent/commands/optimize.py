import typer
from devops_agent.utils import get_llm
from langchain_core.prompts import PromptTemplate

app = typer.Typer()

@app.callback()
def callback():
    """
    Optimize configurations.
    """
    pass

@app.command()
def config(file_path: str):
    """
    Suggest optimizations for configuration files (e.g., Dockerfile, k8s.yaml).
    """
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        
        llm = get_llm()
        template = """
        Analyze the following configuration file and suggest optimizations for security, performance, and readability.
        
        File Content:
        {content}
        """
        prompt = PromptTemplate(template=template, input_variables=["content"])
        chain = prompt | llm
        response = chain.invoke({"content": content})
        print(response.content)
    except FileNotFoundError:
        typer.echo(f"Error: File '{file_path}' not found.")
    except Exception as e:
        typer.echo(f"An error occurred: {str(e)}")
