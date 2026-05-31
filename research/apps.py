import os
from django.apps import AppConfig

class ResearchConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'research'

    def ready(self):
        """
        This method runs once when the Django application starts up.
        We use it to initialize our background task scheduler.
        """
        # This prevents the scheduler from starting twice if Django auto-reloads
        if os.environ.get('RUN_MAIN', None) != 'true':
            from apscheduler.schedulers.background import BackgroundScheduler
            from . import jobs

            scheduler = BackgroundScheduler()
            
            # Let the custom job to run every 1 minute
            scheduler.add_job(jobs.flag_outdated_trials, 'interval', minutes=1)
            
            # Start the background thread
            scheduler.start()
