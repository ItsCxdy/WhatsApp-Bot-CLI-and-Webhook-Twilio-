# app/server.py (UPDATED)
from fastapi import FastAPI, Form
from twilio.twiml.messaging_response import MessagingResponse
from typing import Annotated
import logging
import sys
import os

# Add the parent directory to the path to import 'wa_client'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import settings
from app.wa_client import WhatsAppClient # Import the client

# Initialize the client globally
wa_client = WhatsAppClient()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# FastAPI app setup
app = FastAPI(
    title="WhatsApp Bot Webhook",
    description="Twilio webhook endpoint for handling incoming WhatsApp messages.",
)

@app.get("/", include_in_schema=False)
def health_check():
    """Simple health check endpoint."""
    return {"status": "ok", "message": "WhatsApp Webhook is running."}

@app.post("/webhook")
async def twilio_webhook(
    SmsMessageSid: Annotated[str, Form()],
    AccountSid: Annotated[str, Form()],
    From: Annotated[str, Form()],
    Body: Annotated[str, Form()],
    # Twilio also sends the sender's WhatsApp number in this format:
    ProfileName: Annotated[str, Form()],
):
    """
    Handles incoming POST requests from Twilio when a user sends a message.
    The bot will use TwiML for simple responses and Twilio API for complex/media responses.
    """
    
    # Extract the raw recipient number (e.g., +916395902509)
    # Twilio's 'From' field is always 'whatsapp:+number', so we strip the prefix
    sender_number = From.replace("whatsapp:", "")
    clean_body = Body.strip().upper()
    
    # 1. Log the incoming message
    logging.info(f"Incoming from {ProfileName} ({sender_number}). Body: '{Body}'")
    
    # 2. Initialize TwiML response
    response = MessagingResponse()
    
    # --- Advanced Bot Logic (Using wa_client to send a new API message) ---
    
    if "SEND IMAGE" in clean_body:
        logging.info("-> Processing SEND IMAGE command.")
        
        # Twilio requires media URLs to be publicly accessible (e.g., from a CDN or a web server).
        # Using a publicly accessible image URL for testing purposes:
        MEDIA_URL = "https://demo.twilio.com/owl.png" # Twilio's standard test image
        
        # Send the media message using the WhatsAppClient (This happens separate from the TwiML response)
        wa_client.send_media_message(
            recipient_number=sender_number, 
            message=f"Hello, {ProfileName}! Here is the image you requested.",
            media_url=MEDIA_URL
        )
        
        # Use TwiML to confirm receipt of the command *immediately*
        response.message("✅ Image command received and media sent via API call.")
        
    elif "PING" == clean_body:
        # Simple TwiML response for basic commands
        response.message(f"Pong! Your SID is {SmsMessageSid[-6:]}")
        
    else:
        # Default TwiML response (Echo/Help)
        response.message(
            f"Hello {ProfileName}! You said: '{Body}'. Send 'SEND IMAGE' to test API sending."
        )

    # 3. Return the TwiML XML string
    return str(response)