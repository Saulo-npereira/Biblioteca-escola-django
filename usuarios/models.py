from django.db import models
from django.contrib.auth.models import User


class Livro(models.Model):
    nome = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    disponivel = models.BooleanField(default=True)


    def str(self):
        return self.nome

    @property
    def emprestado(self):
        return Emprestimo.objects.filter(
            livro=self,
            devolvido=False
        ).exists()

    def emprestado_por(self, user):
        return Emprestimo.objects.filter(
            livro=self,
            usuario=user,
            devolvido=False
        ).exists()

class Emprestimo(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    data_emprestimo = models.DateTimeField(auto_now_add=True)
    devolvido = models.BooleanField(default=False)


    def __str__(self):
        return f'{self.usuario} pegou {self.livro}'

class Favoritar(models.Model):
    favoritado = models.ForeignKey(Livro, on_delete=models.CASCADE)
    favoritou = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return f'{self.favoritou} favoritou o livro {self.favoritado}'
# Create your models here.
