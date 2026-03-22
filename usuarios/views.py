from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro, Emprestimo, Favoritar
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib import messages

def cadastrar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        usuario_existe = User.objects.filter(username=nome)
        if usuario_existe:
            context = {
                'message': 'já existe um usuario com esse nome'
            }
            return render(request, 'cadastrar.html', context)
        
        
        usuario = User.objects.create_user(username=nome, email=email, password=senha)
        usuario.save()
        return redirect('usuarios:login')
    return render(request, 'cadastrar.html')

def logar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        senha = request.POST.get('senha')

        usuario = authenticate(username=nome, password=senha)

        if usuario:
            login(request, usuario)

            if usuario.is_superuser:
                return redirect('usuarios:homeprofessor')
            else:
                return redirect('usuarios:homepage')

        else:
            return render(request, 'login.html', {
                'message': 'nome ou senha incorretos'
            })
        
    return render(request, 'login.html')

@login_required(login_url=('login/'))
def home(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        autor = request.POST.get('autor')

        if not nome or not autor:
            livros = Livro.objects.all()
        else:
            livros = Livro.objects.filter(nome=nome, autor=autor)

            for livro in livros:
                livro.peguei = Emprestimo.objects.filter(
                livro=livro,
                usuario=request.user,
                devolvido=False
                ).exists()

            for livro in livros:
                livro.favoritado = Favoritar.objects.filter(
                    favoritado=livro,
                    favoritou=request.user,
                ).exists()

        return render(request, 'homepage.html', {'livros': livros})

    livros = Livro.objects.all()
    for livro in livros:
        livro.peguei = Emprestimo.objects.filter(
            livro=livro,
            usuario=request.user,
            devolvido=False
        ).exists()
    for livro in livros:
        livro.favoritado = Favoritar.objects.filter(
            favoritado=livro,
            favoritou=request.user,
        ).exists()

    return render(request, 'homepage.html', {'livros': livros})

@login_required(login_url='usuarios:login')
def home_professor(request):
    usuario = request.user

    if not usuario.is_superuser:
        return HttpResponse('Você não é professor')
    
    if request.method == 'POST':
        nome = request.POST.get('nome')
        autor = request.POST.get('autor')

        if not nome or not autor:
            livros = Livro.objects.all()
        else:
            livros = Livro.objects.filter(nome=nome, autor=autor)

        return render(request, 'homeprofessor.html', {'livros': livros})

    livros = Livro.objects.all()

    return render(request, 'homeprofessor.html', {'livros': livros})

def addlivro(request):
    if request.user.is_superuser == False:
        return HttpResponse('Você não é professor')
    if request.method == 'POST':
        nome = request.POST.get('nome')
        autor = request.POST.get('autor')

        livro = Livro.objects.create(nome=nome, autor=autor)
        livro.save()
    return render(request, 'addlivro.html')

def deletar_livro(request, livro_id):
    if request.user.is_superuser == False:
        return HttpResponse('Você não é professor')
    livro = get_object_or_404(Livro, id=livro_id)
    livro.delete()
    return redirect('usuarios:homeprofessor')

def emprestar_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)

    # já emprestado
    if Emprestimo.objects.filter(livro=livro, devolvido=False).exists():
        messages.error(request, 'Livro já foi emprestado')
        return redirect('usuarios:homepage')

    # limite
    total = Emprestimo.objects.filter(
        usuario=request.user,
        devolvido=False
    ).count()

    if total >= 3:
        messages.error(request, 'Você já pegou o máximo de 3 livros')
        return redirect('usuarios:homepage')

    Emprestimo.objects.create(livro=livro, usuario=request.user)

    messages.success(request, 'Livro emprestado com sucesso!')
    return redirect('usuarios:homepage')

@login_required(login_url='usuarios:login')
def devolver_livro(request, livro_id):
    emprestimo = Emprestimo.objects.get(
        livro_id=livro_id,
        usuario=request.user,
        devolvido=False
    )

    emprestimo.devolvido = True
    emprestimo.save()

    return redirect('usuarios:homepage')


def favoritar(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)
    favoritado = Favoritar.objects.filter(favoritou=request.user, favoritado=livro)
    if favoritado.exists():
        favoritado.delete()
        return redirect('usuarios:homepage')
    Favoritar.objects.create(favoritou=request.user, favoritado=livro)

    return redirect('usuarios:homepage')

def favoritados(request):
    livros_favoritados = Favoritar.objects.filter( favoritou=request.user).select_related('favoritado')
    return render(request, 'favoritados.html', {'livros': livros_favoritados})

# Create your views here.
