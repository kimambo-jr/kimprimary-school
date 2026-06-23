from rest_framework import viewsets, permissions, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Q
from django.utils import timezone
from apps.common.models import *
from .serializers import *

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'gender']
    search_fields = ['first_name', 'last_name', 'admission_number']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.filter(is_active=True)
    serializer_class = TeacherSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['department', 'gender']
    search_fields = ['first_name', 'last_name', 'email']

class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.filter(is_active=True)
    serializer_class = ClassSerializer

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class AdmissionViewSet(viewsets.ModelViewSet):
    queryset = Admission.objects.all()
    serializer_class = AdmissionSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['status']
    search_fields = ['application_number', 'first_name', 'last_name']

class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.filter(is_published=True)
    serializer_class = NewsSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_featured']
    search_fields = ['title', 'content']
    ordering_fields = ['published_date', 'views_count']

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.filter(is_published=True)
    serializer_class = EventSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_featured']

class GalleryViewSet(viewsets.ModelViewSet):
    queryset = Gallery.objects.filter(is_published=True)
    serializer_class = GallerySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category']

class DownloadViewSet(viewsets.ModelViewSet):
    queryset = Download.objects.filter(is_published=True)
    serializer_class = DownloadSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category']

class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.filter(is_published=True)
    serializer_class = TestimonialSerializer

class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        stats = {
            'total_students': Student.objects.filter(status='active').count(),
            'total_teachers': Teacher.objects.filter(is_active=True).count(),
            'total_classes': Class.objects.filter(is_active=True).count(),
            'pending_admissions': Admission.objects.filter(status='pending').count(),
            'total_news': News.objects.filter(is_published=True).count(),
            'total_events': Event.objects.filter(is_published=True).count(),
            'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
            'total_gallery': Gallery.objects.filter(is_published=True).count(),
            'recent_admissions': AdmissionSerializer(Admission.objects.order_by('-applied_date')[:5], many=True).data,
            'recent_messages': ContactMessageSerializer(ContactMessage.objects.filter(is_read=False)[:5], many=True).data,
        }
        return Response(stats)
