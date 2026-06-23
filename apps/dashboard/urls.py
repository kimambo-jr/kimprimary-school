from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.DashboardHomeView.as_view(), name='home'),
    path('login/', views.DashboardLoginView.as_view(), name='login'),
    path('logout/', views.DashboardLogoutView.as_view(), name='logout'),
    
    # Students
    path('students/', views.StudentListView.as_view(), name='students'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    
    # Teachers
    path('teachers/', views.TeacherListView.as_view(), name='teachers'),
    path('teachers/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher_detail'),
    
    # Admissions
    path('admissions/', views.AdmissionListView.as_view(), name='admissions'),
    path('admissions/<int:pk>/', views.AdmissionDetailView.as_view(), name='admission_detail'),
    path('admissions/<int:pk>/status/', views.AdmissionStatusView.as_view(), name='admission_status'),
    
    # News
    path('news/', views.NewsListView.as_view(), name='news'),
    path('news/create/', views.NewsCreateView.as_view(), name='news_create'),
    path('news/<int:pk>/edit/', views.NewsUpdateView.as_view(), name='news_edit'),
    path('news/<int:pk>/delete/', views.NewsDeleteView.as_view(), name='news_delete'),
    
    # Events
    path('events/', views.EventListView.as_view(), name='events'),
    path('events/create/', views.EventCreateView.as_view(), name='event_create'),
    path('events/<int:pk>/edit/', views.EventUpdateView.as_view(), name='event_edit'),
    path('events/<int:pk>/delete/', views.EventDeleteView.as_view(), name='event_delete'),
    
    # Gallery
    path('gallery/', views.GalleryListView.as_view(), name='gallery'),
    path('gallery/upload/', views.GalleryUploadView.as_view(), name='gallery_upload'),
    
    # Downloads
    path('downloads/', views.DownloadListView.as_view(), name='downloads'),
    path('downloads/upload/', views.DownloadUploadView.as_view(), name='download_upload'),
    
    # Messages
    path('messages/', views.MessageListView.as_view(), name='messages'),
    path('messages/<int:pk>/', views.MessageDetailView.as_view(), name='message_detail'),
    
    # Settings
    path('settings/', views.SettingsView.as_view(), name='settings'),
]
