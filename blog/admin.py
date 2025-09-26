from django.contrib import admin
from .models import Article, Comment, Category, Tag
from django import forms
from django_ckeditor_5.widgets import CKEditor5Widget

class CommentInline(admin.TabularInline):  # or StackedInline
    model = Comment
    extra = 1
    fields = ('author', 'content', 'created_at')
    readonly_fields = ('created_at',)

class ArticleAdminForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = '__all__'
        widgets = {
            'content': CKEditor5Widget(config_name='default'),
        }

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    form = ArticleAdminForm
    list_display = ('id', 'title', 'author', 'created_at', 'updated_at')
    list_filter = ('author', 'categories', 'tags', 'created_at')
    search_fields = ('title', 'content', 'author__username')
    filter_horizontal = ('categories', 'tags')
    inlines = [CommentInline]

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'article', 'author', 'created_at')
    search_fields = ('content', 'author__username')
    list_filter = ('created_at',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
