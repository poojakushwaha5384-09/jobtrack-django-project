from django.shortcuts import render, get_object_or_404, redirect
from .models import JobApplication

# Show all jobs
def job_list(request):
    jobs = JobApplication.objects.all()
    return render(request, 'applications/job_list.html', {'jobs': jobs})

# Show single job
def job_detail(request, slug):
    job = get_object_or_404(JobApplication, slug=slug)
    return render(request, 'applications/job_detail.html', {'job': job})

def job_delete(request, slug):
    job = get_object_or_404(JobApplication, slug=slug)
    job.delete()
    return redirect('job_list')

# Create new job
def job_create(request):
    if request.method == 'POST':
        company = request.POST.get('company_name')
        role = request.POST.get('role')
        date = request.POST.get('application_date')
        status = request.POST.get('status')
        notes = request.POST.get('notes')

        JobApplication.objects.create(
            company_name=company,
            role=role,
            application_date=date,
            status=status,
            notes=notes
        )
        return redirect('job_list')

    return render(request, 'applications/job_create.html')