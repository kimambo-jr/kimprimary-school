from django.views.generic import TemplateView, ListView, DetailView, FormView, View
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.db.models import Count, Q, Sum
from django.utils import timezone
from apps.common.models import *
from .forms import AdmissionForm, ContactForm, EventRegistrationForm

class HomeView(TemplateView):
    template_name = 'public/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['testimonials'] = Testimonial.objects.filter(is_published=True, is_featured=True)[:6]
        context['latest_news'] = News.objects.filter(is_published=True)[:3]
        context['upcoming_events'] = Event.objects.filter(is_published=True, start_date__gte=timezone.now())[:4]
        context['gallery_items'] = Gallery.objects.filter(is_published=True, is_featured=True)[:8]
        context['student_count'] = Student.objects.filter(status='active').count()
        context['teacher_count'] = Teacher.objects.filter(is_active=True).count()
        context['year_founded'] = 2010
        context['achievements'] = 15
        return context

class AboutView(TemplateView):
    template_name = 'public/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teachers'] = Teacher.objects.filter(is_active=True)[:8]
        context['testimonials'] = Testimonial.objects.filter(is_published=True)[:4]
        context['departments'] = Department.objects.all()
        return context

class AcademicsView(TemplateView):
    template_name = 'public/academics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = Class.objects.filter(is_active=True)
        context['subjects'] = Subject.objects.all()
        context['departments'] = Department.objects.all()
        return context

class AdmissionsView(TemplateView):
    template_name = 'public/admissions.html'

class AdmissionApplyView(FormView):
    template_name = 'public/admission_apply.html'
    form_class = AdmissionForm
    success_url = '/admissions/'

    def form_valid(self, form):
        admission = form.save()
        messages.success(self.request, f'Application submitted successfully! Your application number is {admission.application_number}. Please save it to track your application status.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)

class AdmissionTrackView(View):
    template_name = 'public/admission_track.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        app_number = request.POST.get('application_number', '')
        try:
            admission = Admission.objects.get(application_number=app_number)
            return render(request, self.template_name, {'admission': admission, 'searched': True})
        except Admission.DoesNotExist:
            messages.error(request, 'Application number not found.')
            return render(request, self.template_name, {'searched': True})

class NewsListView(ListView):
    model = News
    template_name = 'public/news_list.html'
    context_object_name = 'news'
    paginate_by = 9

    def get_queryset(self):
        queryset = News.objects.filter(is_published=True)
        category = self.request.GET.get('category')
        tag = self.request.GET.get('tag')
        search = self.request.GET.get('q')
        if category:
            queryset = queryset.filter(category__slug=category)
        if tag:
            queryset = queryset.filter(tags__name=tag)
        if search:
            queryset = queryset.filter(Q(title__icontains=search) | Q(content__icontains=search) | Q(excerpt__icontains=search))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = NewsCategory.objects.annotate(count=Count('news'))
        context['featured_news'] = News.objects.filter(is_published=True, is_featured=True)[:3]
        return context

class NewsDetailView(DetailView):
    model = News
    template_name = 'public/news_detail.html'
    context_object_name = 'article'

    def get_object(self):
        obj = super().get_object()
        obj.views_count += 1
        obj.save(update_fields=['views_count'])
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_news'] = News.objects.filter(is_published=True, category=self.object.category).exclude(id=self.object.id)[:3]
        context['recent_news'] = News.objects.filter(is_published=True).exclude(id=self.object.id)[:5]
        return context

class GalleryView(ListView):
    model = Gallery
    template_name = 'public/gallery.html'
    context_object_name = 'items'
    paginate_by = 12

    def get_queryset(self):
        queryset = Gallery.objects.filter(is_published=True)
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category__slug=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = GalleryCategory.objects.all()
        context['videos'] = Video.objects.filter(is_published=True)[:6]
        return context

class EventListView(ListView):
    model = Event
    template_name = 'public/events.html'
    context_object_name = 'events'
    paginate_by = 9

    def get_queryset(self):
        queryset = Event.objects.filter(is_published=True)
        filter_type = self.request.GET.get('filter', 'upcoming')
        if filter_type == 'upcoming':
            queryset = queryset.filter(start_date__gte=timezone.now())
        else:
            queryset = queryset.filter(start_date__lt=timezone.now())
        return queryset

class EventDetailView(DetailView):
    model = Event
    template_name = 'public/event_detail.html'
    context_object_name = 'event'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['other_events'] = Event.objects.filter(is_published=True).exclude(id=self.object.id)[:3]
        return context

class EventRegisterView(FormView):
    form_class = EventRegistrationForm
    template_name = 'public/event_register.html'

    def dispatch(self, request, *args, **kwargs):
        self.event = get_object_or_404(Event, slug=kwargs['slug'], is_published=True)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        registration = form.save(commit=False)
        registration.event = self.event
        registration.save()
        messages.success(self.request, 'Registration successful!')
        return redirect('public:event_detail', slug=self.event.slug)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['event'] = self.event
        return context

class StaffDirectoryView(ListView):
    model = Teacher
    template_name = 'public/staff.html'
    context_object_name = 'teachers'

    def get_queryset(self):
        queryset = Teacher.objects.filter(is_active=True).select_related('department')
        dept = self.request.GET.get('department')
        if dept:
            queryset = queryset.filter(department__code=dept)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.all()
        return context

class ContactView(FormView):
    template_name = 'public/contact.html'
    form_class = ContactForm
    success_url = '/contact/'

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'Thank you for your message! We will get back to you soon.')
        return super().form_valid(form)

class DownloadsView(ListView):
    model = Download
    template_name = 'public/downloads.html'
    context_object_name = 'downloads'
    paginate_by = 12

    def get_queryset(self):
        queryset = Download.objects.filter(is_published=True)
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Download.objects.values_list('category', flat=True).distinct()
        return context

class DownloadFileView(View):
    def get(self, request, slug):
        download = get_object_or_404(Download, slug=slug, is_published=True)
        download.download_count += 1
        download.save(update_fields=['download_count'])
        return redirect(download.file.url)

class SearchView(TemplateView):
    template_name = 'public/search.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '')
        if query:
            context['query'] = query
            context['news_results'] = News.objects.filter(is_published=True).filter(
                Q(title__icontains=query) | Q(content__icontains=query) | Q(excerpt__icontains=query)
            )[:5]
            context['event_results'] = Event.objects.filter(is_published=True).filter(
                Q(title__icontains=query) | Q(description__icontains=query)
            )[:5]
            context['teacher_results'] = Teacher.objects.filter(is_active=True).filter(
                Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(bio__icontains=query)
            )[:5]
        return context
