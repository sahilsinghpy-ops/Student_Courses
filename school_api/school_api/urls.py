from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users.views import RegisterView
from courses.views import (
    CourseViewSet,
    CategoryViewSet,
    SectionViewSet,
    LessonViewSet,
    ReviewViewSet
)
from enrollments.views import EnrollmentViewSet, LessonProgressViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()

router.register('courses', CourseViewSet, basename='course')
router.register('categories', CategoryViewSet, basename='category')
router.register('sections', SectionViewSet, basename='section')
router.register('lessons', LessonViewSet, basename='lesson')
router.register('reviews', ReviewViewSet, basename='review')
router.register('enrollments', EnrollmentViewSet, basename='enrollment')
router.register('lesson-progress', LessonProgressViewSet, basename='lessonprogress')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', RegisterView.as_view()),
    path('login/', TokenObtainPairView.as_view()),
    path('refresh/', TokenRefreshView.as_view()),
    path('', include(router.urls)),
]
