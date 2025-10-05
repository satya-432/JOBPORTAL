from .models import Company

def has_company_processor(request):
    has_company = False
    if request.user.is_authenticated:
        has_company = Company.objects.filter(user=request.user).exists()
    return {'has_company': has_company}
