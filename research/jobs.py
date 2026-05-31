import logging
from datetime import timedelta
from django.utils import timezone
from .models import ClinicalStudy

# Set up a logger so our background task can print messages to the Docker console
logger = logging.getLogger(__name__)

def flag_outdated_trials():
    """
    Automated Cronjob: 
    Scans the PostgreSQL database for clinical trials that have not been 
    updated in the last 30 days. If found, it automatically changes their 
    recruitment status to 'Review Needed' to alert the research team.
    """
    # Calculate the exact date 30 days ago from right now
    threshold_date = timezone.now() - timedelta(days=30)
    
    # Query the database: Find studies older than 30 days that are NOT already flagged
    outdated_studies = ClinicalStudy.objects.filter(
        last_updated__lt=threshold_date
    ).exclude(status='Review Needed')
    
    count = outdated_studies.count()
    
    if count > 0:
        # Bulk update the status of all matching records instantly
        outdated_studies.update(status='Review Needed')
        print(f"CRONJOB ALERT: Successfully flagged {count} outdated clinical trials for review.")
    else:
        print("CRONJOB STATUS: Database scan complete. No outdated trials found.")