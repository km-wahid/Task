from rest_framework.routers import DefaultRouter
from oparation.views import TaskViewset



router = DefaultRouter()
router.register('tasks', TaskViewset, basename='tasks')
urlpatterns = router.urls