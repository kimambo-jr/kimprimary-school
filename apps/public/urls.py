from django.urls import path
from . import views

app_name = 'public'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('academics/', views.AcademicsView.as_view(), name='academics'),
    path('admissions/', views.AdmissionsView.as_view(), name='admissions'),
    path('admissions/apply/', views.AdmissionApplyView.as_view(), name='admission_apply'),
    path('admissions/track/', views.AdmissionTrackView.as_view(), name='admission_track'),
    path('news/', views.NewsListView.as_view(), name='news_list'),
    path('news/<slug:slug>/', views.NewsDetailView.as_view(), name='news_detail'),
    path('gallery/', views.GalleryView.as_view(), name='gallery'),
    path('events/', views.EventListView.as_view(), name='events'),
    path('events/<slug:slug>/', views.EventDetailView.as_view(), name='event_detail'),
    path('events/<slug:slug>/register/', views.EventRegisterView.as_view(), name='event_register'),
    path('staff/', views.StaffDirectoryView.as_view(), name='staff'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('downloads/', views.DownloadsView.as_view(), name='downloads'),
    path('download/<slug:slug>/', views.DownloadFileView.as_view(), name='download_file'),
    path('search/', views.SearchView.as_view(), name='search'),
]
