from django.urls import path
from . import views

urlpatterns = [
    # 當網址為 空字串 時，呼叫 feedback_view (填寫表單頁面)
    path('', views.feedback_view, name='feedback_form'), 
    
    # 當網址為 success/ 時，呼叫 feedback_success_view (成功頁面)
    path('success/', views.feedback_success_view, name='feedback_success'),
]