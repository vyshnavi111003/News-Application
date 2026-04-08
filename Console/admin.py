from django.contrib import admin
from .models import News_Information,Category,Sub_Category
class News_Admin(admin.ModelAdmin):
    list_display = ('News_Title','Cover_Image','Publish_Date',)
    search_fields = ('News_Title',)
    list_filter = ('News_Title',)
    list_display_links = ('News_Title','Publish_Date',)
    # list_editable = ('News_Title','Publish_Date',)
    exclude = ('Document_Attachments',)
admin.site.register(News_Information,News_Admin)
admin.site.register(Category)
admin.site.register(Sub_Category)