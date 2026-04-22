import os
import google.auth
from google.auth.transport.requests import Request

def authenticate(location="global"):
    """
    Authenticates with Google Cloud and returns credentials and project ID.
    Uses ADC (Application Default Credentials).
    """
    credentials, project_id = google.auth.default()
    
    if not credentials.valid:
        credentials.refresh(Request())
        
    return credentials, project_id
