from rest_framework.routers import DefaultRouter
from .views import SubjectViewSet, TaskViewSet

router = DefaultRouter()
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = router.urls