import requests
import json
from collections import Counter  
from django.shortcuts import render
from django.db.models import Q 
from .models import ClinicalStudy

def study_list(request):
    # 1. Start with ALL studies
    studies = ClinicalStudy.objects.all().order_by('-last_updated')

    # 2. Capture the inputs
    search_query = request.GET.get('q', '')
    phase_filter = request.GET.get('phase', '')
    status_filter = request.GET.get('status', '')

    # 3. Apply Dynamic Filters
    if search_query:
        studies = studies.filter(
            Q(nct_id__icontains=search_query) | 
            Q(title__icontains=search_query)
        )
    
    if phase_filter:
        studies = studies.filter(phase=phase_filter)
        
    if status_filter:
        studies = studies.filter(status=status_filter)

    

   # 4.Application-Level Data Aggregation
    
    phase_list = [study.phase.strip() for study in studies]
    phase_counter = Counter(phase_list)
    

    sorted_phases = sorted(phase_counter.items())
    

    phase_labels = [item[0] for item in sorted_phases]
    phase_counts = [item[1] for item in sorted_phases]

    
    status_list = [study.status.strip() for study in studies]
    status_counter = Counter(status_list)
    sorted_statuses = sorted(status_counter.items())
    
    status_labels = [item[0] for item in sorted_statuses]
    status_counts = [item[1] for item in sorted_statuses]

    # 5. Send data to frontend
    context = {
        'studies': studies,
        'phase_labels': json.dumps(phase_labels),
        'phase_counts': json.dumps(phase_counts),
        'status_labels': json.dumps(status_labels),
        'status_counts': json.dumps(status_counts),
        'search_query': search_query,
        'phase_filter': phase_filter,
        'status_filter': status_filter,
    }
    
    return render(request, 'research/study_list.html', context)

def biomarker_analysis(request):
    """
    This view handles the frontend form, sends data to the FastAPI microservice,
    and returns the calculated efficacy score to the user.
    """
    # Fetch studies so the user can select one from a dropdown
    studies = ClinicalStudy.objects.all()
    api_result = None
    error_message = None

    if request.method == 'POST':
        # 1. Get the data submitted from the HTML form
        nct_id = request.POST.get('nct_id')
        patient_age = request.POST.get('patient_age')
        biomarker_level = request.POST.get('biomarker_level')

        # 2. Define the internal Docker URL for the FastAPI service
        fastapi_url = "http://api:8000/api/v1/analyze-efficacy/"
        
        # 3. Format the data exactly as FastAPI expects it
        payload = {
            "nct_id": nct_id,
            "patient_age": int(patient_age),
            "biomarker_expression_level": float(biomarker_level)
        }

        try:
            # 4. Send a POST request to FastAPI
            response = requests.post(fastapi_url, json=payload, timeout=5)
            response.raise_for_status() # Check if the request was successful
            
            # 5. Extract the JSON response from FastAPI
            api_result = response.json() 
        except requests.exceptions.RequestException as e:
            error_message = f"Microservice Connection Failed: {str(e)}"

    # Pass the data, result, or error back to the HTML template
    context = {
        'studies': studies,
        'api_result': api_result,
        'error_message': error_message
    }
    return render(request, 'research/analysis_tool.html', context)