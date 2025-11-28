from django.contrib import admin

from .models import Category, BluePost

class CategoryAdmin(admin.ModelAdmin):
    
    list_display = ('id', 'title')
    
    list_display_links = ('id', 'title')

class BluePostAdmin(admin.ModelAdmin):
    
    list_display = ('id','title')
    
    list_display_links = ('id', 'title')

admin.site.register(Category,CategoryAdmin)

admin.site.register(BluePost, BluePostAdmin)
