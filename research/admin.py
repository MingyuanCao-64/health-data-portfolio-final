from django.contrib import admin
from .models import ClinicalStudy

# Customize how the model is displayed in the Django Admin interface
@admin.register(ClinicalStudy)
class ClinicalStudyAdmin(admin.ModelAdmin):
    # Columns to display in the list view
    list_display = ('nct_id', 'title', 'phase', 'status', 'last_updated')
    
    # Add a search bar that queries these specific fields
    search_fields = ('nct_id', 'title', 'condition')
    
    # Add filter options on the right sidebar
    list_filter = ('phase', 'status')
