from django.contrib import admin
from django.urls import path, include # 記得要匯入 include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 將所有空路徑導向 feedback 這個 app 的 urls 設定
    path('', include('feedback.urls')), 
    path('leave/', include('leave.urls')),
]