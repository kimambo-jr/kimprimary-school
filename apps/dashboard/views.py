from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView, FormView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.shortcuts import redirect, render, get_object_or_404
from django.contrib import messages
from django.db.models import Count, Q
from apps.common.models import *

class DashboardLoginView(LoginView):
    template_name = 'dashboard/login.html'
    
    def get_success_url(self):
        return reverse_lazy('dashboard:home')

class DashboardLogoutView(LogoutView):
    next_page = reverse_lazy('dashboard:login')

class DashboardHomeView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/home.html'
    login_url = reverse_lazy('dashboard:login')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.filter(status='active').count()
        context['total_teachers'] = Teacher.objects.filter(is_active=True).count()
        context['total_classes'] = Class.objects.filter(is_active=True).count()
        context['pending_admissions'] = Admission.objects.filter(status='pending').count()
        context['unread_messages'] = ContactMessage.objects.filter(is_read=False).count()
        context['recent_admissions'] = Admission.objects.order_by('-applied_date')[:5]
        context['recent_messages'] = ContactMessage.objects.filter(is_read=False)[:5]
        context['total_news'] = News.objects.filter(is_published=True).count()
        context['total_events'] = Event.objects.filter(is_published=True).count()
        return context

class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'dashboard/students.html'
    context_object_name = 'students'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

    def get_queryset(self):
        qs = Student.objects.all()
        search = self.request.GET.get('q')
        status = self.request.GET.get('status')
        if search:
            qs = qs.filter(Q(admission_number__icontains=search) | Q(first_name__icontains=search) | Q(last_name__icontains=search) | Q(parent_name__icontains=search))
        if status:
            qs = qs.filter(status=status)
        return qs

class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = 'dashboard/student_detail.html'
    context_object_name = 'student'
    login_url = reverse_lazy('dashboard:login')

class TeacherListView(LoginRequiredMixin, ListView):
    model = Teacher
    template_name = 'dashboard/teachers.html'
    context_object_name = 'teachers'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

    def get_queryset(self):
        qs = Teacher.objects.all()
        search = self.request.GET.get('q')
        dept = self.request.GET.get('department')
        if search:
            qs = qs.filter(Q(employee_number__icontains=search) | Q(first_name__icontains=search) | Q(last_name__icontains=search) | Q(email__icontains=search))
        if dept:
            qs = qs.filter(department__id=dept)
        return qs

class TeacherDetailView(LoginRequiredMixin, DetailView):
    model = Teacher
    template_name = 'dashboard/teacher_detail.html'
    context_object_name = 'teacher'
    login_url = reverse_lazy('dashboard:login')

class AdmissionListView(LoginRequiredMixin, ListView):
    model = Admission
    template_name = 'dashboard/admissions.html'
    context_object_name = 'admissions'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

    def get_queryset(self):
        qs = Admission.objects.all()
        status = self.request.GET.get('status')
        search = self.request.GET.get('q')
        if status:
            qs = qs.filter(status=status)
        if search:
            qs = qs.filter(Q(application_number__icontains=search) | Q(first_name__icontains=search) | Q(last_name__icontains=search) | Q(parent_name__icontains=search))
        return qs

class AdmissionDetailView(LoginRequiredMixin, DetailView):
    model = Admission
    template_name = 'dashboard/admission_detail.html'
    context_object_name = 'admission'
    login_url = reverse_lazy('dashboard:login')

class AdmissionStatusView(LoginRequiredMixin, View):
    def post(self, request, pk):
        admission = get_object_or_404(Admission, pk=pk)
        status = request.POST.get('status')
        remarks = request.POST.get('remarks', '')
        if status in dict(Admission.STATUS_CHOICES):
            admission.status = status
            admission.remarks = remarks
            admission.save()
            messages.success(request, f'Application {admission.application_number} status updated to {status}')
        return redirect('dashboard:admission_detail', pk=pk)

class NewsListView(LoginRequiredMixin, ListView):
    model = News
    template_name = 'dashboard/news.html'
    context_object_name = 'news_list'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

class NewsCreateView(LoginRequiredMixin, CreateView):
    model = News
    template_name = 'dashboard/news_form.html'
    fields = ['title', 'category', 'excerpt', 'content', 'featured_image', 'tags', 'is_published', 'is_featured']
    success_url = reverse_lazy('dashboard:news')
    login_url = reverse_lazy('dashboard:login')

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'News article created successfully!')
        return super().form_valid(form)

class NewsUpdateView(LoginRequiredMixin, UpdateView):
    model = News
    template_name = 'dashboard/news_form.html'
    fields = ['title', 'category', 'excerpt', 'content', 'featured_image', 'tags', 'is_published', 'is_featured']
    success_url = reverse_lazy('dashboard:news')
    login_url = reverse_lazy('dashboard:login')

    def form_valid(self, form):
        messages.success(self.request, 'News article updated successfully!')
        return super().form_valid(form)

class NewsDeleteView(LoginRequiredMixin, DeleteView):
    model = News
    success_url = reverse_lazy('dashboard:news')
    login_url = reverse_lazy('dashboard:login')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'News article deleted.')
        return super().delete(request, *args, **kwargs)

class EventListView(LoginRequiredMixin, ListView):
    model = Event
    template_name = 'dashboard/events.html'
    context_object_name = 'events'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

class EventCreateView(LoginRequiredMixin, CreateView):
    model = Event
    template_name = 'dashboard/event_form.html'
    fields = ['title', 'description', 'venue', 'start_date', 'end_date', 'featured_image', 'is_published', 'is_featured', 'registration_required']
    success_url = reverse_lazy('dashboard:events')
    login_url = reverse_lazy('dashboard:login')

    def form_valid(self, form):
        messages.success(self.request, 'Event created successfully!')
        return super().form_valid(form)

class EventUpdateView(LoginRequiredMixin, UpdateView):
    model = Event
    template_name = 'dashboard/event_form.html'
    fields = ['title', 'description', 'venue', 'start_date', 'end_date', 'featured_image', 'is_published', 'is_featured', 'registration_required']
    success_url = reverse_lazy('dashboard:events')
    login_url = reverse_lazy('dashboard:login')

    def form_valid(self, form):
        messages.success(self.request, 'Event updated successfully!')
        return super().form_valid(form)

class EventDeleteView(LoginRequiredMixin, DeleteView):
    model = Event
    success_url = reverse_lazy('dashboard:events')
    login_url = reverse_lazy('dashboard:login')

class GalleryListView(LoginRequiredMixin, ListView):
    model = Gallery
    template_name = 'dashboard/gallery.html'
    context_object_name = 'items'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

class GalleryUploadView(LoginRequiredMixin, CreateView):
    model = Gallery
    template_name = 'dashboard/gallery_form.html'
    fields = ['title', 'description', 'category', 'image', 'is_featured', 'is_published']
    success_url = reverse_lazy('dashboard:gallery')
    login_url = reverse_lazy('dashboard:login')

    def form_valid(self, form):
        messages.success(self.request, 'Image uploaded successfully!')
        return super().form_valid(form)

class DownloadListView(LoginRequiredMixin, ListView):
    model = Download
    template_name = 'dashboard/downloads.html'
    context_object_name = 'downloads'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

class DownloadUploadView(LoginRequiredMixin, CreateView):
    model = Download
    template_name = 'dashboard/download_form.html'
    fields = ['title', 'category', 'description', 'file', 'is_published']
    success_url = reverse_lazy('dashboard:downloads')
    login_url = reverse_lazy('dashboard:login')

    def form_valid(self, form):
        messages.success(self.request, 'File uploaded successfully!')
        return super().form_valid(form)

class MessageListView(LoginRequiredMixin, ListView):
    model = ContactMessage
    template_name = 'dashboard/messages.html'
    context_object_name = 'messages_list'
    paginate_by = 20
    login_url = reverse_lazy('dashboard:login')

class MessageDetailView(LoginRequiredMixin, DetailView):
    model = ContactMessage
    template_name = 'dashboard/message_detail.html'
    context_object_name = 'msg'
    login_url = reverse_lazy('dashboard:login')

    def get_object(self):
        obj = super().get_object()
        if not obj.is_read:
            obj.is_read = True
            obj.save(update_fields=['is_read'])
        return obj

class SettingsView(LoginRequiredMixin, UpdateView):
    model = SiteSetting
    template_name = 'dashboard/settings.html'
    fields = ['site_name', 'tagline', 'logo', 'favicon', 'email', 'phone', 'address', 
              'city', 'about_us', 'vision', 'mission', 'core_values', 'school_history',
              'facebook', 'twitter', 'instagram', 'youtube', 'linkedin',
              'map_embed_url', 'working_hours', 'meta_description', 'meta_keywords']
    success_url = reverse_lazy('dashboard:settings')
    login_url = reverse_lazy('dashboard:login')

    def get_object(self, queryset=None):
        obj, created = SiteSetting.objects.get_or_create(pk=1)
        return obj

    def form_valid(self, form):
        messages.success(self.request, 'Settings saved successfully!')
        return super().form_valid(form)
