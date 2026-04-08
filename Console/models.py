# from django.db import models
# from datetime import datetime
# # Create your models here.
# class News_Information(models.Model):
#     News_Code = models.PositiveIntegerField()
#     News_Title=models.CharField(max_length=100)
#     News_Short_Summary=models.CharField(max_length=300)
#     News_Full_Description=models.TextField()
#     News_Type_Choices=[('Announcement','Announcement'),('Update','Update'),('Alert','Alert'),('Events','Events'),('Press Release','Press Release')]
#     News_type=models.CharField(max_length=50,choices=News_Type_Choices)
#     category=models.CharField(max_length=100,blank=True,null=True)
#     Sub_Category=models.CharField(max_length=100,blank=True,null=True)
#     Publish_Date=models.DateField(default=datetime.now)
#     Publish_Time=models.TimeField(default=datetime.now)
#     Expiry_Date=models.DateField(null=True,blank=True)
#     Publication_Status_Choices=[('Draft','Draft'),('Scheduled','Scheduled'),('Published','Published'),('Archived','Archived')]
#     Publication_Status=models.CharField(max_length=50,choices=Publication_Status_Choices)
#     Visibility_Choices=[('public','public'),('Registered users','Registered users'),('Internal','Internal')]
#     visibility=models.CharField(max_length=50,choices=Visibility_Choices,default='public')
#     Featured_News=models.BooleanField(default=False)
#     Priority_order=models.PositiveIntegerField(default=0)
#     Cover_Image=models.ImageField(blank=True,null=True)
#     Image_caption=models.CharField(max_length=300,blank=True,null=True)
#     Image_Alt_Text=models.CharField(max_length=300,blank=True,null=True)
#     Gallery_Images=models.ImageField(blank=True,null=True)
#     Video_URL=models.URLField(blank=True,null=True)
#     Document_Attachments=models.FileField(upload_to='news.png',blank=True,null=True)
# def __str__(self):
#     return self.News_Title


from django.db import models
from datetime import datetime

class Category(models.Model):
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.category
class Sub_Category(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='subcategories')
    sub_category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.sub_category
# Create your models here.
class News_Information(models.Model):
    # news_id=models.AutoField(primary_key=True)
    news_code=models.IntegerField(blank=True,null=True)
    News_Title=models.CharField(max_length=100)
    News_Short_Summary=models.CharField(max_length=300)
    News_Full_Description=models.TextField()
    News_Type_Choices=[('Announcement','Announcement'),('Update','Update'),('Alert','Alert'),('Events','Events'),('Press Release','Press Release')]
    News_type=models.CharField(max_length=50,choices=News_Type_Choices)

    category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True,blank=True)
    sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE,null=True,blank=True)

    Publish_Date=models.DateField(default=datetime.now())
    Publish_Time=models.TimeField(default=datetime.now().time())
    Expiry_Date=models.DateField(null=True,blank=True)
    Publication_Status_Choices=[('Draft','Draft'),('Scheduled','Scheduled'),('Published','Published'),('Archived','Archived')]
    Publication_Status=models.CharField(max_length=50,choices=Publication_Status_Choices,null=True,blank=True,default='Published')
    Visibility_Choices=[('public','public'),('Registered users','Registered users'),('Internal','Internal')]
    visibility=models.CharField(max_length=50,choices=Visibility_Choices,default='public',null=True,blank=True)
    Featured_News=models.BooleanField(default=True)
    Priority_order=models.PositiveIntegerField(default=0)
    Cover_Image=models.ImageField(upload_to='news.png/',blank=True,null=True)
    Image_caption=models.CharField(max_length=300,blank=True,null=True)
    Image_Alt_Text=models.CharField(max_length=300,blank=True,null=True)
    Gallery_Images=models.ImageField(upload_to='news.png/',blank=True,null=True)
    Video_URL=models.URLField(blank=True,null=True)
    Document_Attachments=models.FileField(upload_to='news_documents/',blank=True,null=True)
def __str__(self):
    return self.News_Title