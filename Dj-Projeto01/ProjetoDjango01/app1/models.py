from django.db import models

# Create your models here.
class Produto(models.Model):
    
    nome = models.CharField(max_length=100, verbose_name="Nome do Produto")
    
    qnt_em_estoque = models.IntegerField(default=0, verbose_name="Quantidade em estoque")
    
    disponivel = models.BooleanField(default=True, verbose_name="Está disponível?")
    
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço")
    
    data_criacao = models.DateField(auto_now_add=True, verbose_name="Data Criação")
    
    ultima_atualizacao = models.DateTimeField(auto_now=True, verbose_name="Última Atualização")
    
    descricao = models.TextField(blank=True, verbose_name="Descrição do Produto")
    
    CATEGORIAS = [
        ('EL', 'Eletrônicos'),
        ('CL', 'Casa e lazer'),
        ('MT', 'Material Escolar'),
        ('OU', 'Outros')
    ]
    
    categoria = models.CharField(
        max_length=2,
        choices=CATEGORIAS,
        default='OU',
        verbose_name='Categoria'
    )
    
    
def __str__(self):
    return self.nome
