from django.urls import path
from . import views

urlpatterns = [
    path('request/', views.leave_request_view, name='leave_request'),
    path('success/', views.leave_success_view, name='leave_success'),
    path('list/', views.leave_list_view, name='leave_list'),
]

