from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
import uuid
import qrcode
from io import BytesIO
from django.core.files import File


class UsherManager(BaseUserManager):
    """Custom manager for Usher model"""
    def create_user(self, email, full_name, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is required')
        email = self.normalize_email(email)
        user = self.model(email=email, full_name=full_name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, full_name, password, **extra_fields)


class Usher(AbstractBaseUser, PermissionsMixin):
    """Custom user model for Ushers and Admins"""
    ROLE_CHOICES = [
        ('usher', 'Usher'),
        ('admin', 'Admin'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='usher')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UsherManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    class Meta:
        db_table = 'ushers'
        verbose_name = 'Usher'
        verbose_name_plural = 'Ushers'

    def __str__(self):
        return f"{self.full_name} ({self.email})"


class Teen(models.Model):
    """Model for Teen members"""
    EDUCATION_LEVEL_CHOICES = [
        ('JHS', 'Junior High School'),
        ('SHS', 'Senior High School'),
        ('Graduate', 'Graduate'),
    ]

    AREA_CHOICES = [
        ('Dansoman', 'Dansoman'),
        ('Kaneshie', 'Kaneshie'),
        ('Mamprobi', 'Mamprobi'),
        ('Korle Bu', 'Korle Bu'),
        ('Other', 'Other'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    parent_name = models.CharField(max_length=255, blank=True, null=True)
    parent_phone = models.CharField(max_length=20, blank=True, null=True)
    area = models.CharField(max_length=50, choices=AREA_CHOICES, default='Other')
    education_level = models.CharField(max_length=20, choices=EDUCATION_LEVEL_CHOICES, default='JHS')
    bol_key = models.CharField(max_length=10, unique=True, editable=False)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    date_registered = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'teens'
        verbose_name = 'Teen'
        verbose_name_plural = 'Teens'
        ordering = ['full_name']

    def __str__(self):
        return f"{self.full_name} ({self.bol_key})"

    def save(self, *args, **kwargs):
        # Generate BOL-Key if not exists
        if not self.bol_key:
            year = timezone.now().year % 100  # Last 2 digits of year
            last_teen = Teen.objects.filter(bol_key__startswith=f"{year}-").order_by('bol_key').last()
            if last_teen:
                last_number = int(last_teen.bol_key.split('-')[1])
                new_number = last_number + 1
            else:
                new_number = 1
            self.bol_key = f"{year}-{new_number:03d}"

        super().save(*args, **kwargs)

        # Generate QR code if not exists
        if not self.qr_code:
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(str(self.id))
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")

            buffer = BytesIO()
            img.save(buffer, format='PNG')
            file_name = f'qr_{self.bol_key}.png'
            self.qr_code.save(file_name, File(buffer), save=False)
            super().save(update_fields=['qr_code'])

    @property
    def parent_hint(self):
        """Returns masked parent phone for tie-breaker"""
        if self.parent_phone and len(self.parent_phone) >= 4:
            return f"{self.parent_name or 'Parent'} (****{self.parent_phone[-3:]})"
        return self.parent_name or "N/A"


class Attendance(models.Model):
    """Model for tracking attendance"""
    SERVICE_TYPE_CHOICES = [
        ('Sunday Service', 'Sunday Service'),
        ('Wednesday Service', 'Wednesday Service'),
        ('Special Event', 'Special Event'),
    ]

    CHECK_IN_METHOD_CHOICES = [
        ('qr_code', 'QR Code'),
        ('bol_key', 'BOL Key'),
        ('manual', 'Manual Search'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    teen = models.ForeignKey(Teen, on_delete=models.CASCADE, related_name='attendances')
    usher = models.ForeignKey(Usher, on_delete=models.SET_NULL, null=True, related_name='check_ins')
    service_type = models.CharField(max_length=50, choices=SERVICE_TYPE_CHOICES, default='Sunday Service')
    check_in_method = models.CharField(max_length=20, choices=CHECK_IN_METHOD_CHOICES, default='qr_code')
    check_in_time = models.DateTimeField(default=timezone.now)
    date = models.DateField(default=timezone.now)

    class Meta:
        db_table = 'attendance'
        verbose_name = 'Attendance'
        verbose_name_plural = 'Attendance Records'
        ordering = ['-check_in_time']
        unique_together = ['teen', 'date', 'service_type']

    def __str__(self):
        return f"{self.teen.full_name} - {self.date} ({self.service_type})"
