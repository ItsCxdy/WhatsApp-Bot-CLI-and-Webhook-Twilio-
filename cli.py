# cli.py
import typer
# Removed from typing import Annotated
import os
import sys

# Add the project root to the path to import 'app' module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    # We must import these for the Typer commands to run
    from app.wa_client import WhatsAppClient
    from app.config import settings, get_config_summary
except ValueError as e:
    # If the config validation fails, catch it here and exit gracefully
    print(f"FATAL CONFIG ERROR: {e}", file=sys.stderr)
    sys.exit(1)


app = typer.Typer(help="CLI controller for the WhatsApp Bot Testing System (Twilio).")
wa_client = WhatsAppClient()

@app.command(name="check-config", help="Displays the loaded configuration summary.")
def check_config():
    """Outputs the configuration loaded from the .env file."""
    typer.echo(get_config_summary())
    typer.echo("\nReady to send messages.")


@app.command(name="send", help="Sends a text message to the configured target phone.")
def send_message(
    # WORKAROUND FOR PYTHON 3.14 / ANNOTATED CONFLICT
    # Define the option/default directly without Annotated
    message: str = typer.Option(
        ..., # The ellipsis '...' means this argument is required if no default is provided
        "--msg", 
        "-m", 
        help="The text message to send."
    ),
    to_number: str = typer.Option(
        settings.TARGET_PHONE, # Default value passed directly to the function's default
        "--to", 
        "-t", 
        help="The recipient phone number (E.164 format). Defaults to TARGET_PHONE from .env.",
    ) 
    # The 'typer.Option' object is now the default value of the argument,
    # which Typer processes. This usually sidesteps the complex Annotated/inspect logic.
):
    """
    Sends a text message using the WhatsApp client.
    """
    if not message:
        # This check is technically redundant now because of the '...' in typer.Option, 
        # but kept for safety.
        typer.echo(typer.style("Error: Message body cannot be empty.", fg=typer.colors.RED))
        raise typer.Exit(code=1)

    typer.echo(typer.style(f"\n--- CLI Initiated Send ---", fg=typer.colors.BRIGHT_BLUE))
    
    # Use the client to send the message
    result = wa_client.send_text_message(to_number, message)
    
    if result.get('sid'):
        typer.echo(typer.style(f"✅ Success! Message SID: {result['sid']}", fg=typer.colors.GREEN))
    elif result.get('error'):
        typer.echo(typer.style(f"❌ Failure! See error details above.", fg=typer.colors.RED))
    
    typer.echo(typer.style(f"--------------------------\n", fg=typer.colors.BRIGHT_BLUE))


if __name__ == "__main__":
    app()