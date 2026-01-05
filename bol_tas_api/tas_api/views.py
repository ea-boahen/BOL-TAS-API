from rest_framework import status, generics, views
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from django.db.models import Q, Count
from django.utils import timezone
from datetime import timedelta, date
from .models import Teen, Attendance, Usher
from .serializers import (
    TeenRegistrationSerializer, TeenRecoverSerializer, TeenSearchSerializer,
    TeenDetailSerializer, CheckInSerializer, AttendanceSerializer,
    UsherSerializer, UsherInviteSerializer, UsherDeactivateSerializer
)
from .permissions import IsAdminUser, IsUsherOrAdmin
from django.core.mail import send_mail
from django.conf import settings
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from django.http import HttpResponse


# ============= PUBLIC & TEEN ENDPOINTS =============

class TeenRegistrationView(generics.CreateAPIView):
    """POST /teens/register/ - Register a new teen"""
    serializer_class = TeenRegistrationSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        teen = serializer.save()

        # Send email with QR code and BOL-Key
        try:
            subject = 'Welcome to BOL Teens - Your BOL-Key'
            message = f"""
            Dear {teen.full_name},

            Welcome to Bread of Life Teens Attendance System!

            Your BOL-Key is: {teen.bol_key}

            You can use this key or scan your QR code (attached) to check in at services.

            God bless you!
            Bread of Life Church
            """
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [teen.email],
                fail_silently=False,
            )
        except Exception as e:
            print(f"Email sending failed: {e}")

        return Response({
            'message': 'Registration successful! Check your email for your BOL-Key and QR code.',
            'bol_key': teen.bol_key,
            'teen_id': teen.id
        }, status=status.HTTP_201_CREATED)


class TeenRecoverView(views.APIView):
    """POST /teens/recover/ - Resend BOL-Key/QR to email"""
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = TeenRecoverSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        try:
            teen = Teen.objects.get(email=email)

            # Resend email
            subject = 'BOL Teens - Your BOL-Key Recovery'
            message = f"""
            Dear {teen.full_name},

            Your BOL-Key is: {teen.bol_key}

            You can use this key or scan your QR code to check in at services.

            God bless you!
            Bread of Life Church
            """
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [teen.email],
                fail_silently=False,
            )

            return Response({
                'message': 'BOL-Key has been sent to your email.'
            }, status=status.HTTP_200_OK)
        except Teen.DoesNotExist:
            return Response({
                'error': 'No teen found with this email address.'
            }, status=status.HTTP_404_NOT_FOUND)


# ============= USHER & CHECK-IN ENDPOINTS =============

class UsherLoginView(TokenObtainPairView):
    """POST /auth/login/ - Exchange usher credentials for JWT token"""
    pass


class CheckInView(views.APIView):
    """POST /attendance/check-in/ - Mark attendance via QR UUID or BOL-Key"""
    permission_classes = [IsUsherOrAdmin]

    def post(self, request):
        serializer = CheckInSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        identifier = serializer.validated_data['identifier']
        method = serializer.validated_data['method']
        service_type = serializer.validated_data['service_type']

        # Find teen by identifier
        teen = None
        if method == 'qr_code':
            try:
                teen = Teen.objects.get(id=identifier)
            except (Teen.DoesNotExist, ValueError):
                return Response({
                    'error': 'Invalid QR code.'
                }, status=status.HTTP_404_NOT_FOUND)
        elif method == 'bol_key':
            try:
                teen = Teen.objects.get(bol_key=identifier)
            except Teen.DoesNotExist:
                return Response({
                    'error': 'Invalid BOL-Key.'
                }, status=status.HTTP_404_NOT_FOUND)

        if not teen:
            return Response({
                'error': 'Teen not found.'
            }, status=status.HTTP_404_NOT_FOUND)

        # Check if already checked in today for this service
        today = timezone.now().date()
        existing = Attendance.objects.filter(
            teen=teen,
            date=today,
            service_type=service_type
        ).first()

        if existing:
            return Response({
                'error': f'{teen.full_name} has already checked in today for {service_type}.',
                'check_in_time': existing.check_in_time
            }, status=status.HTTP_400_BAD_REQUEST)

        # Create attendance record
        attendance = Attendance.objects.create(
            teen=teen,
            usher=request.user,
            service_type=service_type,
            check_in_method=method,
            date=today
        )

        return Response({
            'message': f'{teen.full_name} checked in successfully!',
            'teen': {
                'name': teen.full_name,
                'bol_key': teen.bol_key,
                'area': teen.area
            },
            'check_in_time': attendance.check_in_time
        }, status=status.HTTP_201_CREATED)


class TeenSearchView(generics.ListAPIView):
    """GET /teens/search/ - Fuzzy search by name"""
    serializer_class = TeenSearchSerializer
    permission_classes = [IsUsherOrAdmin]

    def get_queryset(self):
        query = self.request.query_params.get('q', '')
        if query:
            return Teen.objects.filter(
                Q(full_name__icontains=query) | Q(bol_key__icontains=query)
            ).filter(is_active=True)
        return Teen.objects.none()


class TeenDetailView(generics.RetrieveAPIView):
    """GET /teens/{id}/ - View specific teen's profile and attendance history"""
    serializer_class = TeenDetailSerializer
    permission_classes = [IsUsherOrAdmin]
    queryset = Teen.objects.all()


# ============= ADMINISTRATIVE DASHBOARD ENDPOINTS =============

class DashboardSummaryView(views.APIView):
    """GET /dashboard/summary/ - Key metrics"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        today = timezone.now().date()

        total_members = Teen.objects.filter(is_active=True).count()
        present_today = Attendance.objects.filter(date=today).values('teen').distinct().count()
        percentage = (present_today / total_members * 100) if total_members > 0 else 0

        # Calculate growth (compare with last month)
        last_month = today - timedelta(days=30)
        members_last_month = Teen.objects.filter(
            date_registered__lte=last_month,
            is_active=True
        ).count()
        growth = total_members - members_last_month

        return Response({
            'total_members': total_members,
            'present_today': present_today,
            'attendance_percentage': round(percentage, 2),
            'growth_last_month': growth
        })


class DashboardTrendsView(views.APIView):
    """GET /dashboard/trends/ - Chart data for last X weeks"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        weeks = int(request.query_params.get('weeks', 8))
        today = timezone.now().date()

        labels = []
        data = []
        visitors = []

        for i in range(weeks - 1, -1, -1):
            week_date = today - timedelta(weeks=i)
            week_start = week_date - timedelta(days=week_date.weekday())
            week_end = week_start + timedelta(days=6)

            labels.append(week_start.strftime('%b %d'))

            # Count attendance for the week
            week_attendance = Attendance.objects.filter(
                date__gte=week_start,
                date__lte=week_end
            ).values('teen').distinct().count()

            data.append(week_attendance)

            # Count new registrations (visitors)
            new_teens = Teen.objects.filter(
                date_registered__date__gte=week_start,
                date_registered__date__lte=week_end
            ).count()

            visitors.append(new_teens)

        return Response({
            'labels': labels,
            'attendance': data,
            'new_members': visitors
        })


class DashboardDistributionView(views.APIView):
    """GET /dashboard/distro/ - Pie chart data for residential areas"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        distribution = Teen.objects.filter(is_active=True).values('area').annotate(
            count=Count('id')
        ).order_by('-count')

        labels = [item['area'] for item in distribution]
        data = [item['count'] for item in distribution]

        return Response({
            'labels': labels,
            'data': data
        })


class DashboardMissingView(views.APIView):
    """GET /dashboard/missing/ - Shepherding List: Teens absent for 3+ consecutive weeks"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        today = timezone.now().date()
        three_weeks_ago = today - timedelta(weeks=3)

        # Get all active teens
        all_teens = Teen.objects.filter(is_active=True)
        missing_list = []

        for teen in all_teens:
            # Check last attendance
            last_attendance = teen.attendances.order_by('-date').first()

            if not last_attendance or last_attendance.date < three_weeks_ago:
                # Calculate weeks absent
                if last_attendance:
                    weeks_absent = (today - last_attendance.date).days // 7
                    last_seen = last_attendance.date
                else:
                    weeks_absent = "Never attended"
                    last_seen = None

                missing_list.append({
                    'full_name': teen.full_name,
                    'weeks_absent': weeks_absent,
                    'last_seen': last_seen,
                    'phone': teen.phone or teen.parent_phone,
                    'area': teen.area
                })

        return Response(missing_list)


class DashboardUshersView(views.APIView):
    """GET /dashboard/ushers/ - Audit log of check-ins performed by each usher"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        # Get date range from query params
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)

        ushers = Usher.objects.filter(is_active=True)
        audit_log = []

        for usher in ushers:
            check_ins = Attendance.objects.filter(
                usher=usher,
                date__gte=start_date
            ).count()

            audit_log.append({
                'usher_name': usher.full_name,
                'email': usher.email,
                'role': usher.role,
                'check_ins_count': check_ins
            })

        return Response(audit_log)


class DashboardDemographicsView(views.APIView):
    """GET /dashboard/demo/ - Demographic breakdown (JHS, SHS, Graduates)"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        demographics = Teen.objects.filter(is_active=True).values('education_level').annotate(
            count=Count('id')
        ).order_by('education_level')

        labels = [item['education_level'] for item in demographics]
        data = [item['count'] for item in demographics]

        return Response({
            'labels': labels,
            'data': data
        })


# ============= DATA EXPORT & MANAGEMENT ENDPOINTS =============

class ExportExcelView(views.APIView):
    """GET /reports/excel/ - Download formatted .xlsx file"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        # Create workbook
        wb = openpyxl.Workbook()

        # Sheet 1: Teen Members
        ws1 = wb.active
        ws1.title = "Teen Members"

        # Headers
        headers = ['BOL-Key', 'Full Name', 'Email', 'Phone', 'Parent Name', 'Parent Phone', 'Area', 'Education Level', 'Date Registered']
        ws1.append(headers)

        # Style headers
        for cell in ws1[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            cell.alignment = Alignment(horizontal="center")

        # Add data
        teens = Teen.objects.filter(is_active=True).order_by('full_name')
        for teen in teens:
            ws1.append([
                teen.bol_key,
                teen.full_name,
                teen.email,
                teen.phone or '',
                teen.parent_name or '',
                teen.parent_phone or '',
                teen.area,
                teen.education_level,
                teen.date_registered.strftime('%Y-%m-%d')
            ])

        # Sheet 2: Attendance Summary
        ws2 = wb.create_sheet("Attendance Summary")
        headers2 = ['Date', 'Service Type', 'Total Attendance']
        ws2.append(headers2)

        # Style headers
        for cell in ws2[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
            cell.alignment = Alignment(horizontal="center")

        # Get attendance summary for last 30 days
        thirty_days_ago = timezone.now().date() - timedelta(days=30)
        attendance_summary = Attendance.objects.filter(
            date__gte=thirty_days_ago
        ).values('date', 'service_type').annotate(
            count=Count('id')
        ).order_by('-date')

        for record in attendance_summary:
            ws2.append([
                record['date'].strftime('%Y-%m-%d'),
                record['service_type'],
                record['count']
            ])

        # Sheet 3: Missing Members
        ws3 = wb.create_sheet("Missing Members")
        headers3 = ['Full Name', 'BOL-Key', 'Last Seen', 'Weeks Absent', 'Phone', 'Area']
        ws3.append(headers3)

        # Style headers
        for cell in ws3[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="E74C3C", end_color="E74C3C", fill_type="solid")
            cell.alignment = Alignment(horizontal="center")

        # Get missing members
        today = timezone.now().date()
        three_weeks_ago = today - timedelta(weeks=3)
        all_teens = Teen.objects.filter(is_active=True)

        for teen in all_teens:
            last_attendance = teen.attendances.order_by('-date').first()

            if not last_attendance or last_attendance.date < three_weeks_ago:
                if last_attendance:
                    weeks_absent = (today - last_attendance.date).days // 7
                    last_seen = last_attendance.date.strftime('%Y-%m-%d')
                else:
                    weeks_absent = "Never"
                    last_seen = "Never"

                ws3.append([
                    teen.full_name,
                    teen.bol_key,
                    last_seen,
                    weeks_absent,
                    teen.phone or teen.parent_phone or '',
                    teen.area
                ])

        # Prepare response
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = f'attachment; filename=BOL_TAS_Report_{timezone.now().strftime("%Y%m%d")}.xlsx'

        wb.save(response)
        return response


class UsherManageView(views.APIView):
    """POST /ushers/manage/ - Invite new usher or deactivate existing account"""
    permission_classes = [IsAdminUser]

    def post(self, request):
        action = request.data.get('action')

        if action == 'invite':
            serializer = UsherInviteSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            usher = serializer.save()

            return Response({
                'message': f'Usher {usher.full_name} has been created successfully.',
                'usher': UsherSerializer(usher).data
            }, status=status.HTTP_201_CREATED)

        elif action == 'deactivate':
            serializer = UsherDeactivateSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            try:
                usher = Usher.objects.get(id=serializer.validated_data['usher_id'])
                usher.is_active = serializer.validated_data['is_active']
                usher.save()

                status_text = 'activated' if usher.is_active else 'deactivated'
                return Response({
                    'message': f'Usher {usher.full_name} has been {status_text}.'
                })
            except Usher.DoesNotExist:
                return Response({
                    'error': 'Usher not found.'
                }, status=status.HTTP_404_NOT_FOUND)

        else:
            return Response({
                'error': 'Invalid action. Use "invite" or "deactivate".'
            }, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """List all ushers"""
        ushers = Usher.objects.all().order_by('-date_joined')
        serializer = UsherSerializer(ushers, many=True)
        return Response(serializer.data)
