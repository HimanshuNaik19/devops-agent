import typer
import docker

app = typer.Typer()

@app.callback()
def callback():
    """
    Deploy applications and manage Docker containers.
    """
    pass

@app.command()
def list_containers():
    """
    List running Docker containers.
    """
    try:
        client = docker.from_env()
        containers = client.containers.list()
        if not containers:
            typer.echo("No running containers found.")
        for container in containers:
            typer.echo(f"{container.short_id}: {container.name} ({container.status})")
    except docker.errors.DockerException:
        typer.echo("Error: Could not connect to Docker. Is it running?")
    except Exception as e:
        typer.echo(f"An error occurred: {str(e)}")

@app.command()
def run(image: str):
    """
    Run a Docker container from an image.
    """
    try:
        client = docker.from_env()
        typer.echo(f"Pulling logging image: {image}...")
        client.images.pull(image)
        container = client.containers.run(image, detach=True)
        typer.echo(f"Started container {container.short_id} from image {image}.")
    except Exception as e:
        typer.echo(f"An error occurred: {str(e)}")
