import click
import os

from app.main import greetings


@click.group()
def cli():
    pass


@cli.command()
@click.option("-n", "--name", type=str, required=True, help="Your name.")
def greet(name):
    print(greetings(name))


cli.add_command(greet)


if __name__ == "__main__":
    cli()
