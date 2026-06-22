from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.tokens import RefreshToken


class UserSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True)
    college_display = serializers.CharField(source='get_college_display', read_only=True)
    is_admin = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = User
        fields = (
            'id',
            'username',
            'email',
            'password',
            'name',
            'college',
            'college_display',
            'phone',
            'role',
            'is_admin',
        )
        read_only_fields = (
            'role',
            'is_admin',
            'college_display',
        )

    def get_is_admin(self, obj):
        return obj.is_staff or obj.role == 'admin'

    def create(self, validated_data):
        email = validated_data.get('email')
        username = validated_data.get('username') or email
        password = validated_data.pop('password')

        user = User.objects.create(
            username=username,
            email=email,
            college=validated_data.get('college', ''),
            phone=validated_data.get('phone', ''),
            role='user',
        )

        user.set_password(password)
        user.save()

        return user


class UserLoginSerializer(serializers.Serializer):
    email = serializers.CharField(max_length=100)
    password = serializers.CharField(max_length=128, write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        if not User.objects.filter(email=email).exists():
            raise serializers.ValidationError("존재하지 않는 이메일입니다.")

        user = User.objects.get(email=email)

        if not user.check_password(password):
            raise serializers.ValidationError("비밀번호가 올바르지 않습니다.")

        token = RefreshToken.for_user(user)

        return {
            'id': user.id,
            'email': user.email,
            'username': user.username,
            'name' : user.name,
            'college': user.college,
            'college_display': user.get_college_display(),
            'phone': user.phone,
            'role': user.role,
            'is_admin': user.is_staff or user.role == 'admin',
            'access': str(token.access_token),
            'refresh': str(token),
        }
            
