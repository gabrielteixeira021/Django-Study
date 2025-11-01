from django import forms
from app1.models import Produto

class ProdutoForm(forms.ModelForm):
    class Meta: 
        model = Produto
        fields = [
            'nome',
            'qnt_em_estoque',
            'preco',
            'data_criacao',
            'ultima_atualizacao',
            'descricao',
            'categoria'
        ]   # lista de campos que serão exibidos no formulário
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
            'data_criacao': forms.DateInput(attrs={'type': 'date'}),
            'ultima_atualizacao': forms.DateTimeInput(attrs={'type': 'datetime-local'})
        }   # personalização dos campos