from django import forms
from .models import LeaveRequest
import datetime

class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = [
            'full_name',
            'email',
            'department',
            'leave_type',
            'start_date',
            'end_date',
            'reason',
        ]
        labels = {
            'full_name': '姓名',
            'email': '電子郵件',
            'department': '部門',
            'leave_type': '請假類型',
            'start_date': '開始日期',
            'end_date': '結束日期',
            'reason': '請假原因',
        }
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'reason': forms.Textarea(attrs={'rows': 4}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')

        if start and end and end < start:
            raise forms.ValidationError("結束日期不可早於開始日期。")

        today = datetime.date.today()
        if start and start < today:
            raise forms.ValidationError("開始日期不可早於今天。")

        return cleaned_data
