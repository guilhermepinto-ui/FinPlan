
from rest_framework import serializers
from core.models import Receita, Despesa, Relatorio

class ReceitaSerializer(serializers.ModelSerializer):
	class Meta:
		model = Receita
		fields = '__all__'

class DespesaSerializer(serializers.ModelSerializer):
	class Meta:
		model = Despesa
		fields = '__all__'

class RelatorioSerializer(serializers.ModelSerializer):
	class Meta:
		model = Relatorio
		fields = '__all__'
