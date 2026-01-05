from rest_framework import serializers
from .models import Teen, Attendance, Usher
from django.contrib.auth.password_validation import validate_password


class TeenRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for teen registration"""
    class Meta:
        model = Teen
        fields = ['full_name', 'email', 'phone', 'parent_name', 'parent_phone', 'area', 'education_level']
    
    def create(self, validated_data):
        teen = Teen.objects.create(**validated_data)
        # TODO: Send email with QR code and BOL-Key
        return teen


class TeenRecoverSerializer(serializers.Serializer):
    """Serializer for recovering BOL-Key"""
    email = serializers.EmailField()


class TeenSearchSerializer(serializers.ModelSerializer):
    """Serializer for teen search results"""
    is_duplicate_name = serializers.SerializerMethodField()
    parent_hint = serializers.CharField(read_only=True)
    
    class Meta:
        model = Teen
        fields = ['id', 'full_name', 'bol_key', 'area', 'is_duplicate_name', 'parent_hint']
    
    def get_is_duplicate_name(self, obj):
        # Check if there are other teens with similar names
        similar_count = Teen.objects.filter(full_name__iexact=obj.full_name).count()
        return similar_count > 1


class TeenDetailSerializer(serializers.ModelSerializer):
    """Serializer for teen profile details"""
    attendance_history = serializers.SerializerMethodField()
    
    class Meta:
        model = Teen
        fields = ['id', 'full_name', 'email', 'phone', 'parent_name', 'parent_phone', 
                  'area', 'education_level', 'bol_key', 'date_registered', 'attendance_history']
    
    def get_attendance_history(self, obj):
        recent_attendance = obj.attendances.all()[:10]
        return AttendanceSerializer(recent_attendance, many=True).data


class AttendanceSerializer(serializers.ModelSerializer):
    """Serializer for attendance records"""
    teen_name = serializers.CharField(source='teen.full_name', read_only=True)
    usher_name = serializers.CharField(source='usher.full_name', read_only=True)
    
    class Meta:
        model = Attendance
        fields = ['id', 'teen', 'teen_name', 'usher', 'usher_name', 'service_type', 
                  'check_in_method', 'check_in_time', 'date']
        read_only_fields = ['id', 'check_in_time', 'date']


class CheckInSerializer(serializers.Serializer):
    """Serializer for check-in requests"""
    identifier = serializers.CharField(help_text="BOL-Key or QR UUID")
    method = serializers.ChoiceField(choices=['bol_key', 'qr_code', 'manual'])
    service_type = serializers.ChoiceField(
        choices=['Sunday Service', 'Wednesday Service', 'Special Event'],
        default='Sunday Service'
    )


class UsherSerializer(serializers.ModelSerializer):
    """Serializer for usher management"""
    class Meta:
        model = Usher
        fields = ['id', 'email', 'full_name', 'role', 'is_active', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class UsherInviteSerializer(serializers.Serializer):
    """Serializer for inviting new ushers"""
    email = serializers.EmailField()
    full_name = serializers.CharField(max_length=255)
    role = serializers.ChoiceField(choices=['usher', 'admin'], default='usher')
    password = serializers.CharField(write_only=True, validators=[validate_password])
    
    def create(self, validated_data):
        usher = Usher.objects.create_user(
            email=validated_data['email'],
            full_name=validated_data['full_name'],
            password=validated_data['password'],
            role=validated_data.get('role', 'usher')
        )
        return usher


class UsherDeactivateSerializer(serializers.Serializer):
    """Serializer for deactivating ushers"""
    usher_id = serializers.UUIDField()
    is_active = serializers.BooleanField()

