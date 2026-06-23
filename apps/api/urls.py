from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'students', views.StudentViewSet)
router.register(r'teachers', views.TeacherViewSet)
router.register(r'classes', views.ClassViewSet)
router.register(r'subjects', views.SubjectViewSet)
router.register(r'admissions', views.AdmissionViewSet)
router.register(r'news', views.NewsViewSet)
router.register(r'events', views.EventViewSet)
router.register(r'gallery', views.GalleryViewSet)
router.register(r'downloads', views.DownloadViewSet)
router.register(r'testimonials', views.TestimonialViewSet)
router.register(r'contacts', views.ContactMessageViewSet)
router.register(r'departments', views.DepartmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/', include('rest_framework.urls')),
    path('stats/', views.DashboardStatsView.as_view(), name='api-stats'),
]
