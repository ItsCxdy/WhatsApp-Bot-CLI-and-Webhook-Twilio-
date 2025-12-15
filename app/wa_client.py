# app/wa_client.py (UPDATED)
import requests
from typing import Dict, Any

from .config import settings

class WhatsAppClient:
    """
    Client for interacting with the Twilio WhatsApp Sandbox API.
    Handles message construction and API request/response using Basic Auth.
    """
    def __init__(self):
        # Twilio's messages API endpoint
        self.BASE_URL = (
            f"https://api.twilio.com/2010-04-01/Accounts/"
            f"{settings.TWILIO_ACCOUNT_SID}/Messages.json"
        )
        self.AUTH = (settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        self.FROM_NUMBER = settings.TWILIO_SANDBOX_NUMBER

    def _send_request(self, payload: Dict[str, str]) -> Dict[str, Any]:
        """Internal helper to execute the Twilio POST request."""
        try:
            response = requests.post(
                self.BASE_URL, 
                auth=self.AUTH, 
                data=payload,
                timeout=10
            )
            response.raise_for_status() 
            
            success_data = response.json()
            print(f"<- API Success: Message SID {success_data.get('sid')}")
            return success_data

        except requests.exceptions.HTTPError as errh:
            # Enhanced error reporting for Twilio API errors
            print(f"<- API Error (HTTP): {errh}")
            try:
                error_data = response.json()
                print(f"   Details: Code {error_data.get('code')}: {error_data.get('message')}")
                return error_data
            except Exception:
                print("   Details: Could not parse error response JSON.")
                return {"error": "API HTTP Error", "details": str(errh)}

        except requests.exceptions.RequestException as err:
            print(f"<- API Error (General): {err}")
            return {"error": "General Request Error", "details": str(err)}


    def send_text_message(self, recipient_number: str, message: str) -> Dict[str, Any]:
        """
        Sends a simple text message via Twilio.
        """
        to_number = f"whatsapp:{recipient_number}" 
        
        payload = {
            "To": to_number,
            "From": self.FROM_NUMBER,
            "Body": message
        }

        print(f"-> Sending message via Twilio Sandbox to {recipient_number}: '{message[:30]}...'")
        return self._send_request(payload)


    def send_media_message(self, recipient_number: str, message: str, media_url: str) -> Dict[str, Any]:
        """
        Sends a message with attached media (like an image).
        """
        to_number = f"whatsapp:{recipient_number}"
        
        payload = {
            "To": to_number,
            "From": self.FROM_NUMBER,
            "Body": message,
            "MediaUrl": media_url # New parameter for media
        }
        
        print(f"-> Sending MEDIA message via Twilio Sandbox to {recipient_number}: '{message[:30]}...' with URL {media_url[:30]}...")
        return self._send_request(payload)