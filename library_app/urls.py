from rest_framework.routers import DefaultRouter
from .views import LibraryRecordViewSet

router = DefaultRouter()
router.register("library-records", LibraryRecordViewSet)

urlpatterns = router.urls
