from django.urls import path
from . import views

# Set an application namespace
app_name = 'research'

urlpatterns = [
    # Map the root URL of this app to the study_list view
    path('', views.study_list, name='study_list'),
    path('analyze/', views.biomarker_analysis, name='biomarker_analysis'),
]