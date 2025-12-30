from django.contrib import admin
from .models import LeaveRequest

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    # 設定列表要顯示哪些欄位 [cite: 230-237]
    list_display = (
        'full_name', 
        'department', 
        'leave_type', 
        'start_date', 
        'end_date', 
        'status', # 狀態欄位
        'submitted_at'
    )
    
    # 讓管理員直接在列表就能修改狀態 (不必點進詳細頁)
    list_editable = ('status',)
    
    # 右側篩選器 [cite: 239]
    list_filter = ('status', 'leave_type', 'department')
    
    # 搜尋框 [cite: 240]
    search_fields = ('full_name', 'email')
    
    # 預設排序：最新申請的排在上面
    ordering = ('-submitted_at',)