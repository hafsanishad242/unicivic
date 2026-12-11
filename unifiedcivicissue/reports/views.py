from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .forms import IssueReportForm
from .models import IssueReport

def home(request):
    """Renders the homepage with a report issue button."""
    return render(request, 'home.html')

@login_required(login_url='/login/')  # Restrict access to logged-in users
def report_create(request):
    """Handles issue reporting."""
    if request.method == 'POST':
        form = IssueReportForm(request.POST, request.FILES)
        if form.is_valid():
            # ✅ Check for duplicate issue (same category, same approx. location)
            existing_issue = IssueReport.objects.filter(
                Q(latitude__range=(form.cleaned_data['latitude'] - 0.0001, form.cleaned_data['latitude'] + 0.0001)),
                Q(longitude__range=(form.cleaned_data['longitude'] - 0.0001, form.cleaned_data['longitude'] + 0.0001)),
                category=form.cleaned_data['category']
            ).first()

            if existing_issue:
                messages.warning(request, "This issue has already been reported!")
                return redirect('reports:report_issue')  # Redirect back to report form

            form.save()
            messages.success(request, "Issue reported successfully!")
            return redirect('reports:report_list')  # Redirect to map tracking page
        
        else:
            print("Form Errors:", form.errors)  # ✅ Debugging line

    else:
        form = IssueReportForm()
    
    return render(request, 'reports/report_form.html', {'form': form})

def report_list(request):
    """Displays a map with reported issues."""
    reports = IssueReport.objects.all()
    return render(request, 'reports/reports.html', {'reports': reports})

def report_detail(request, pk):
    """Displays detailed issue information when clicking on a map pin."""
    report = get_object_or_404(IssueReport, pk=pk)
    return render(request, 'reports/report_detail.html', {'report': report})

def report_data(request):
    """API endpoint to provide JSON data for the map."""
    reports = IssueReport.objects.all()
    data = [
        {
            "id": report.id,
            "latitude": report.latitude,
            "longitude": report.longitude,
            "category": report.category,
            "description": report.description,
            "image_url": report.image.url if report.image else None,
            "status": report.status
        }
        for report in reports
    ]
    return JsonResponse(data, safe=False)

def dashboard(request):
    """Admin dashboard displaying all reported issues."""
    reports = IssueReport.objects.all().order_by('-reported_at')
    return render(request, 'reports/dashboard.html', {'reports': reports})
