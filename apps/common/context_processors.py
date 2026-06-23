from .models import SiteSetting

def site_settings(request):
    try:
        settings = SiteSetting.objects.first()
    except:
        settings = None
    return {
        'site_settings': settings,
        'site_name': settings.site_name if settings else 'Kim Primary School',
        'meta_description': settings.meta_description if settings and settings.meta_description else 'Kim Primary School - Excellence in Education',
        'meta_keywords': settings.meta_keywords if settings else 'school, education, primary school',
    }
