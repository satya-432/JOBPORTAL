from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Company, Application
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from .forms import ApplyForm

def home(request):
    companies = Company.objects.all()
    has_company = Company.objects.filter(user=request.user).exists() if request.user.is_authenticated else False
    return render(request, 'home.html', {'companies': companies, 'has_company': has_company})

@login_required(login_url='login')
def hr_view(request):
    if not Company.objects.filter(user=request.user).exists():
        messages.error(request, "🚫 You don't have permission to view HR dashboard.")
        return redirect('home')

    jobs = Company.objects.filter(user=request.user)
    applications = Application.objects.filter(job__in=jobs).select_related('applicant', 'job')
    return render(request, 'hr.html', {
        'applications': applications,
        'has_permission': True,
        'has_company': True
    })

def loginUser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        portal_type = request.POST.get('portal_type')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if portal_type == 'hr':
                return redirect('hr')
            elif portal_type == 'jobseeker':
                return redirect('jobseeker')
            elif portal_type == 'admin':
                return redirect('/admin/')
            else:
                messages.error(request, 'Invalid portal type selected.')
        else:
            messages.error(request, 'Invalid username or password.')
        return redirect('login')
    return render(request, 'login.html')

def logoutUser(request):
    logout(request)
    return redirect('login')

def registerUser(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        currUser = form.save()
        Company.objects.create(user=currUser, name=currUser.username)
        messages.success(request, 'Registration successful! You can now login.')
        return redirect('login')
    elif request.method == 'POST':
        messages.error(request, 'Registration failed. Please check the form.')

    return render(request, 'register.html', {'form': form})

@login_required(login_url='login')
def applyPage(request, company_id):
    company = get_object_or_404(Company, id=company_id)
    form = ApplyForm(request.POST or None, request.FILES or None)
    success = False

    if request.method == 'POST':
        if form.is_valid():
            candidate = form.save(commit=False)
            candidate.user = request.user  # link candidate to user
            candidate.save()
            candidate.company.set([company])

            # ✅ create Application entry too
            Application.objects.create(job=company, applicant=request.user)

            success = True
        else:
            messages.error(request, "⚠ Please correct the form errors.")

    return render(request, 'apply.html', {'form': form, 'success': success})

def jobseeker_view(request):
    companies = Company.objects.all()
    has_company = Company.objects.filter(user=request.user).exists() if request.user.is_authenticated else False
    return render(request, 'Jobseeker.html', {'companies': companies, 'has_company': has_company})

def about_view(request):
    return render(request, 'about.html')

def navbar_view(request):
    has_company = Company.objects.filter(user=request.user).exists() if request.user.is_authenticated else False
    return render(request, 'navbar.html', {'has_company': has_company})

def main_view(request):
    return render(request, 'main.html')
