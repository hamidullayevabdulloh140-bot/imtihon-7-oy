from rest_framework import serializers
from .models import Course, Student, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"
        read_only_fields = ['id'] 

    def validate_price(self, price):
        if price <= 0:
            raise serializers.ValidationError("narx noto‘g‘ri")
        return price


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = "__all__"

    def validate(self, data):
        if Enrollment.objects.filter(
            student=data["student"],
            course=data["course"]
        ).exists():
            raise serializers.ValidationError("Allaqachon yozilgan")
        return data
