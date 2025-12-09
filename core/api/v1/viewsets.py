
from rest_framework import viewsets
from core.models import Receita, Despesa, Relatorio
from core.api.v1.serializers import ReceitaSerializer, DespesaSerializer, RelatorioSerializer
from rest_framework.permissions import IsAuthenticated

class ReceitaViewSet(viewsets.ModelViewSet):
	queryset = Receita.objects.filter(is_deleted=False)
	serializer_class = ReceitaSerializer

	permission_classes = [IsAuthenticated]

class DespesaViewSet(viewsets.ModelViewSet):
	queryset = Despesa.objects.filter(is_deleted=False)
	serializer_class = DespesaSerializer

	permission_classes = [IsAuthenticated]

class RelatorioViewSet(viewsets.ModelViewSet):
	queryset = Relatorio.objects.filter(is_deleted=False)
	serializer_class = RelatorioSerializer

	permission_classes = [IsAuthenticated]