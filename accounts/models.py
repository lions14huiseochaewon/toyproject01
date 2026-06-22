from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('user', '일반 사용자'),
        ('admin', '관리자'),
    )
    COLLEGE_CHOICES = (
        ('humanities', '인문과학대학'),
        ('social_sciences', '사회과학대학'),
        ('natural_sciences', '자연과학대학'),
        ('engineering', '공과대학'),
        ('artificial_intelligence','인공지능대학'),
        ('music', '음악대학'),
        ('art_design', '조형예술대학'),
        ('education', '사범대학'),
        ('business', '경영대학'),
        ('convergence', '신산업융합대학'),
        ('medicine', '의과대학'),
        ('nursing', '간호대학'),
        ('pharmacy', '약학대학'),
        ('scranton', '스크랜튼대학'),
        ('hokma', '호크마교양대학'),
        ('etc','기타'),
    )

    email = models.EmailField(max_length=100, unique=True)
    name = models.CharField(max_length=50, blank=True)
    college = models.CharField(
        max_length=50,
        choices=COLLEGE_CHOICES,
        blank=True
    )
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')

    def __str__(self):
        return self.email
