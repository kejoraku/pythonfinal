from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('pages/', views.PageListView.as_view(), name='page_list'),
    path('pages/create/', views.PageCreateView.as_view(), name='page_create'),
    path('pages/<slug:slug>/', views.PageDetailView.as_view(), name='page_detail'),
    path('pages/<slug:slug>/update/', views.PageUpdateView.as_view(), name='page_update'),
    path('pages/<slug:slug>/delete/', views.PageDeleteView.as_view(), name='page_delete'),
]