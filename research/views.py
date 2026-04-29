from django.shortcuts import render
from .models import ClinicalStudy

def study_list(request):
    # Fetch all clinical studies from the database, ordered by the newest first
    # The '-' sign means descending order
    studies = ClinicalStudy.objects.all().order_by('-last_updated')

    # Create a dictionary to pass the data to the HTML template
    context = {
        'studies': studies
    }
    
    # Render the HTML template with the context data
    return render(request, 'research/study_list.html', context)