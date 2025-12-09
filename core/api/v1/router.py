
from rest_framework.routers import DefaultRouter
from core.api.v1.viewsets import ReceitaViewSet, DespesaViewSet, RelatorioViewSet

router = DefaultRouter()
router.register(r'receitas', ReceitaViewSet)
router.register(r'despesas', DespesaViewSet)
router.register(r'relatorios', RelatorioViewSet)

urlpatterns = router.urls
