from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Article, Tag

from .forms import ArticleForm  # Forms.py dan formani chaqiramiz

class HomePageView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('my-articles')
        return render(request, 'home.html')

class IndexView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        articles = Article.objects.all().order_by('-id')  # Eng yangilari tepada

        context = {
            'articles': articles,
        }
        return render(request, 'index.html', context)


class ArticlesDetailsView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, slug):
        article = get_object_or_404(Article, slug=slug)
        is_author = article.author == request.user
        context = {
            'article': article,
            'is_author': is_author,
        }

        return render(request, 'article-details.html', context)

class UserArticlesListView(LoginRequiredMixin, View):
    login_url = 'login'
    def get(self, request):
        articles = Article.objects.all().filter(author=request.user).order_by('-id')
        context = {
            'articles': articles,
        }

        return render(request, 'user-articles-list.html', context)

class EditArticleView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, slug):
        article = get_object_or_404(Article, slug=slug, author=request.user)
        form = ArticleForm(instance=article)

        # Tags matnli shaklida
        tags_str = ', '.join([tag.name for tag in article.tags.all()])

        context = {
            'article': article,
            'form': form,
            'tags_str': tags_str,
        }
        return render(request, 'edit.html', context)

    def post(self, request, slug):
        article = get_object_or_404(Article, slug=slug, author=request.user)
        form = ArticleForm(request.POST, instance=article)

        if form.is_valid():
            article = form.save()  # Title, context, slug saqlandi

            # Tags o'zgartirish
            tags_data = form.cleaned_data.get('tags_str')
            article.tags.clear()  # Eski taglarni o'chirish

            if tags_data:
                tag_list = [t.strip() for t in tags_data.split(',') if t.strip()]
                for tag in tag_list:
                    tag_obj, created = Tag.objects.get_or_create(name=tag)
                    article.tags.add(tag_obj)

            return redirect('article-details', slug=article.slug)

        context = {
            'article': article,
            'form': form,
        }
        return render(request, 'edit.html', context)

class DeleteArticleConfirm(LoginRequiredMixin, View):
    login_url = 'login'
    def get(self, request, pk):
        article = get_object_or_404(Article, pk=pk, user=request.user)

        context = {
            'article': article,
        }
        return render(request, 'article-confirmation.html', context)

class DeleteArticleView(LoginRequiredMixin,View):
    login_url = 'login'
    def post(self, request, pk):
        article = get_object_or_404(Article, pk=pk, user=request.user)
        article.delete()
        return redirect('home')