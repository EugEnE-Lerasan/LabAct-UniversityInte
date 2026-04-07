from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from student_app.models import Student
from library_app.models import LibraryRecord
from payment_app.models import Payment

class StudentIntegrationSummary(APIView):
    def get(self, request, student_id):
        # 1. Message Routing: Find the specific student
        try:
            student = Student.objects.get(student_id=student_id)
        except Student.DoesNotExist:
            return Response({"error": "Student not found in the system."}, status=status.HTTP_404_NOT_FOUND)

        # Fetch related data from the other "spokes"
        library_record = LibraryRecord.objects.filter(student_id=student_id).first()
        payments = Payment.objects.filter(student_id=student_id)

        # Calculate total tuition paid
        total_paid = sum([p.amount_paid for p in payments])

        # 2. Data Transformation: Combine everything into one clean JSON format
        consolidated_data = {
            "integration_status": "Success",
            "student_profile": {
                "student_id": student.student_id,
                "full_name": student.name,
                "course": student.course,
            },
            "library_clearance": {
                "has_active_fines": library_record.has_fines if library_record else False,
                "total_fines_due": float(library_record.amount_due) if library_record else 0.00
            },
            "financial_status": {
                "total_tuition_paid": float(total_paid),
                "transactions_count": payments.count()
            }
        }

        return Response(consolidated_data, status=status.HTTP_200_OK)