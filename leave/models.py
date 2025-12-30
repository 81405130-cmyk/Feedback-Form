from django.db import models

class LeaveRequest(models.Model):
    LEAVE_TYPES = [
        ('ANNUAL', '年假'),
        ('SICK', '病假'),
        ('PERSONAL', '事假'),
        ('OTHER', '其他'),
    ]

    STATUS_CHOICES = [
        ('PENDING', '待審核'),
        ('APPROVED', '已核准'),
        ('REJECTED', '已拒絕'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    leave_type = models.CharField(max_length=20, choices=LEAVE_TYPES)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Use the display labels for leave_type and status so __str__ is readable
        return f"{self.full_name} - {self.get_leave_type_display()} ({self.get_status_display()})"

