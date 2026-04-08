from django import forms
from .models import News_Information,Category,Sub_Category

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        widgets = {
            'category': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = Sub_Category
        fields = '__all__'
        widgets = {
            'category': forms.Select(attrs={'class':'form-control'}),
            'sub_category': forms.TextInput(attrs={'class':'form-control'})
        }

class NewsForm(forms.ModelForm):
    class Meta:
        model = News_Information
        # fields = ['news_code','Gallery_Images','News_Title','News_Short_Summary','Publish_Date',]
        fields='__all__'
        widgets = {
            'news_code': forms.TextInput(attrs={'class':'form-control'}),
            'Gallery_Images': forms.FileInput(attrs={'class':'form-control'}),
            'News_Title': forms.TextInput(attrs={'class':'form-control'}),
            'News_Short_Summary': forms.TextInput(attrs={'class':'form-control'}),
            'Publish_Date': forms.DateInput(attrs={'class':'form-control', 'type':'date'}),
            # 'category': forms.Select(attrs={'class':'form-control'}),
            # 'sub_category': forms.Select(attrs={'class':'form-control'}),
        }