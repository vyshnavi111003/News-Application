# from django.shortcuts import render,redirect
# from .forms import NewsForms
#
# # Create your views here.
# from .models import News_Information
#
# def showAllnews(request):
#     news = News_Information.objects.all()
#     # context = {
#     #     'news': news
#     # }
#     return render(request,'shownews.html',{'news': news})
#
# def news_details(request,pk):
#     news1 = News_Information.objects.get(id=pk)
#     # context = {
#     #     'news1':news1
#     #  }
#     return render(request,'newsDetails.html',{'news1':news1})
#
#
# def addNewsDetails(request):
#     form=NewsForms()
#     if request.method == 'POST':
#         form = NewsForms(request.POST,request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('showNews')
#
#     context = {
#         'form':form,
#     }
#     return render(request,'addNews.html',context)
#
# def updateNews(request, pk):
#     product = News_Information.objects.get(id=pk)
#     form = NewsForms(instance=product)
#
#     if request.method == 'POST':
#         form = NewsForms(request.POST, request.FILES, instance=product)
#         if form.is_valid():
#             form.save()
#             return  redirect('showNews')
#
#     context = {
#         'form': form
#     }
#
#     return render(request, 'updateNews.html', context)
#
# def deleteNews(request,pk):
#     product = News_Information.objects.get(id=pk)
#     product.delete()
#     return redirect('showNews')
#
# from django.shortcuts import render, redirect, get_object_or_404
# from django.http import JsonResponse
# from django.contrib import messages
# from .models import News_Information
# from .forms import NewsForms  # You'll need to create this form
# import json
#
#
# # =========================
# # NEWS LIST VIEW
# # =========================
# def newsList(request):
#     news_list = News_Information.objects.all().order_by('-Publish_Date')  # Latest first
#     return render(request, 'newsList.html', {'news_list': news_list})
#
#
# # =========================
# # DELETE FROM LIST MODAL
# # =========================
# def newsDelete(request, id):
#     news = get_object_or_404(News_Information, id=id)
#
#     if request.method == "POST":
#         news.delete()
#         messages.success(request, 'News deleted successfully!')
#         return redirect('newsList')
#
#     return redirect('newsList')
#
#
# # =========================
# # EDIT FROM MODAL
# # =========================
# def EditNews(request, pk):
#     news = get_object_or_404(News_Information, id=pk)
#
#     if request.method == 'POST':
#         # Basic Information
#         news.news_code = request.POST.get('news_code')
#         news.News_Title = request.POST.get('News_Title')
#         news.News_Short_Summary = request.POST.get('News_Short_Summary')
#         news.News_Full_Description = request.POST.get('News_Full_Description')
#         news.News_type = request.POST.get('News_type')
#         news.category = request.POST.get('category')
#         news.Sub_Category = request.POST.get('Sub_Category')
#
#         # Date & Time
#         news.Publish_Date = request.POST.get('Publish_Date')
#         news.Publish_Time = request.POST.get('Publish_Time')
#         news.Expiry_Date = request.POST.get('Expiry_Date') or None
#
#         # Status & Visibility
#         news.Publication_Status = request.POST.get('Publication_Status')
#         news.visibility = request.POST.get('visibility')
#
#         # Featured Settings
#         news.Featured_News = request.POST.get('Featured_News') == 'True'
#         news.Priority_order = request.POST.get('Priority_order') or 0
#
#         # Images
#         news.Image_caption = request.POST.get('Image_caption')
#         news.Image_Alt_Text = request.POST.get('Image_Alt_Text')
#
#         # Media
#         news.Video_URL = request.POST.get('Video_URL')
#
#         # File uploads
#         if 'Cover_Image' in request.FILES:
#             news.Cover_Image = request.FILES['Cover_Image']
#         if 'Gallery_Images' in request.FILES:
#             news.Gallery_Images = request.FILES['Gallery_Images']
#         if 'Document_Attachments' in request.FILES:
#             news.Document_Attachments = request.FILES['Document_Attachments']
#
#         try:
#             news.save()
#             messages.success(request, 'News updated successfully!')
#         except Exception as e:
#             messages.error(request, f'Error updating news: {str(e)}')
#
#     return redirect('newsList')
#
#
# # =========================
# # JSON FOR VIEW MODAL
# # =========================
# def newsDetailsJson(request, pk):
#     news = get_object_or_404(News_Information, id=pk)
#
#     # Format date and time for display
#     publish_date = news.Publish_Date.strftime('%Y-%m-%d') if news.Publish_Date else ''
#     publish_time = news.Publish_Time.strftime('%H:%M:%S') if news.Publish_Time else ''
#     expiry_date = news.Expiry_Date.strftime('%Y-%m-%d') if news.Expiry_Date else ''
#
#     data = {
#         'id': news.id,
#         'news_code': news.news_code,
#         'News_Title': news.News_Title,
#         'News_Short_Summary': news.News_Short_Summary,
#         'News_Full_Description': news.News_Full_Description,
#         'News_type': news.News_type,
#         'category': news.category,
#         'Sub_Category': news.Sub_Category,
#         'Publish_Date': publish_date,
#         'Publish_Time': publish_time,
#         'Expiry_Date': expiry_date,
#         'Publication_Status': news.Publication_Status,
#         'visibility': news.visibility,
#         'Featured_News': news.Featured_News,
#         'Priority_order': news.Priority_order,
#         'Cover_Image': news.Cover_Image.url if news.Cover_Image else '',
#         'Image_caption': news.Image_caption,
#         'Image_Alt_Text': news.Image_Alt_Text,
#         'Gallery_Images': news.Gallery_Images.url if news.Gallery_Images else '',
#         'Video_URL': news.Video_URL,
#         'Document_Attachments': news.Document_Attachments.url if news.Document_Attachments else '',
#     }
#
#     return JsonResponse(data)
#
#
# # =========================
# # ADD NEWS (if needed)
# # =========================
# def addNews(request):
#     if request.method == 'POST':
#         form = NewsForms(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'News added successfully!')
#             return redirect('newsList')
#     else:
#         form = NewsForms()
#
#     return render(request, 'addNews.html', {'form': form})
#
#
# # =========================
# # NEWS DETAIL PAGE (for direct link)
# # =========================
# def newsDetail(request, pk):
#     news = get_object_or_404(News_Information, id=pk)
#     return render(request, 'newsDetails.html', {'new1': news})
#
#
# from django.contrib import messages
# from django.shortcuts import redirect, render
# # from django.http import HttpResponse
# from .models import News_Information
# from .forms import NewsForms
# import json
#
#
# def add_News(request):
#     if request.method == 'POST':
#         print("=" * 50)
#         print("ADD NEWS - POST Data Received:")
#         for key, value in request.POST.items():
#             print(f"{key}: {value}")
#         print("FILES:", request.FILES)
#         print("=" * 50)
#
#         try:
#             # Create form instance with POST data and FILES
#             form = NewsForms(request.POST, request.FILES)
#
#             if form.is_valid():
#                 # Save the form
#                 news = form.save()
#                 print(f"✓ News saved successfully with ID: {news.id}")
#                 print(f"✓ News Title: {news.News_Title}")
#                 messages.success(request, f'News "{news.News_Title}" added successfully!')
#             else:
#                 # Print form errors
#                 print("✗ Form errors:", form.errors)
#
#                 # Create detailed error message
#                 error_messages = []
#                 for field, errors in form.errors.items():
#                     field_name = field
#                     # Try to get a more readable field name
#                     if hasattr(form.Meta.model, field):
#                         field_obj = form.Meta.model._meta.get_field(field)
#                         field_name = getattr(field_obj, 'verbose_name', field)
#                     error_messages.append(f"{field_name}: {', '.join(errors)}")
#
#                 error_text = " • ".join(error_messages)
#                 messages.error(request, f'Please correct the following errors: {error_text}')
#
#         except Exception as e:
#             print(f"✗ Exception in add_News: {str(e)}")
#             import traceback
#             traceback.print_exc()
#             messages.error(request, f'Error adding news: {str(e)}')
#
#         # Always redirect back to news list
#         return redirect('newsList')
#
#     # For GET requests, redirect to news list
#     return redirect('newsList')
#
# def searchBar(request):
#     if request.method == 'GET':  # get = Get => True
#         query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
#         if query:  # True
#             news = News_Information.objects.filter(News_Title__icontains=query)  # 999 = 4 records found
#             return render(request, 'searchbar.html', {"news": news})
#         else:
#             print("No Products Found to show in the Database")
#             return render(request, 'searchbar.html', {})


from django.shortcuts import render,redirect,get_object_or_404
from .forms import NewsForm
from .models import News_Information,Category,Sub_Category
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse,HttpResponseRedirect
from django.contrib import messages
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
import json

def showAllnews(request):
    news = News_Information.objects.all()  # queryset , the table values get in list in tuple format|products is an variable
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(news, 1)  # Setting total number of products in a page : 3

    try:
        news = paginator.page(page_num)  #
    except PageNotAnInteger:
        news = paginator.page(1)
    except EmptyPage:
        news = paginator.page(paginator.num_pages)
    context = {
        'news': news
    }  # 1st products is keys and 2nd products is value
    return render(request,'showNews.html',context)
def news(request,pk):
    new1=News_Information.objects.get(id=pk)
    return render(request,'newsDetails.html',{'new1':new1})

@login_required(login_url='accounts/login')
def addNewsDetails(request):
    form=NewsForm()
    if request.method=="POST":
        form=NewsForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('showNews')
    context={
        'form':form
    }
    return render(request,'addNews.html',context)

@login_required(login_url='accounts/login')
def updateNewsDetails(request,pk):
    news=News_Information.objects.get(id=pk)
    form=NewsForm(instance=news)
    if request.method=="POST":
        form=NewsForm(request.POST,request.FILES,instance=news)
        if form.is_valid():
            form.save()
            return redirect('showNews')
    context={
        'form':form
    }
    return render(request,'updateNews.html',context)

@login_required(login_url='accounts/login')
def deleteNewsDetails(request,pk):
    news=News_Information.objects.get(id=pk)
    news.delete()
    return redirect('showNews')



# =========================
# NEWS LIST VIEW
# =========================
def newsList(request):
    categories = Category.objects.all()
    subcategories = Sub_Category.objects.all()
    news_list = News_Information.objects.all().order_by('-Publish_Date')  # Latest first
    return render(request, 'newsList.html', {
        'news_list': news_list,
        'categories': categories,
        'subcategories': subcategories,
    })


# =========================
# DELETE FROM LIST MODAL
# =========================
@login_required(login_url='accounts/login')
def newsDelete(request, id):
    news = get_object_or_404(News_Information, id=id)

    if request.method == "POST":
        news.delete()
        messages.success(request, 'News deleted successfully!')
        return redirect('newsList')

    return redirect('newsList')


# =========================
# EDIT FROM MODAL
# =========================
@login_required(login_url='accounts/login')
def EditNews(request, pk):
    news = get_object_or_404(News_Information, id=pk)

    if request.method == 'POST':
        # Basic Information
        news.news_code = request.POST.get('news_code')
        news.News_Title = request.POST.get('News_Title')
        news.News_Short_Summary = request.POST.get('News_Short_Summary')
        news.News_Full_Description = request.POST.get('News_Full_Description')
        news.News_type = request.POST.get('News_type')

        # news.category = request.POST.get('category')
        # news.sub_category = request.POST.get('sub_category')

        news.category_id = request.POST.get('category')
        news.sub_category_id = request.POST.get('sub_category')

        # Date & Time
        news.Publish_Date = request.POST.get('Publish_Date')
        news.Publish_Time = request.POST.get('Publish_Time')
        news.Expiry_Date = request.POST.get('Expiry_Date') or None

        # Status & Visibility
        news.Publication_Status = request.POST.get('Publication_Status')
        news.visibility = request.POST.get('visibility')

        # Featured Settings
        news.Featured_News = request.POST.get('Featured_News') == 'True'
        news.Priority_order = request.POST.get('Priority_order') or 0

        # Images
        news.Image_caption = request.POST.get('Image_caption')
        news.Image_Alt_Text = request.POST.get('Image_Alt_Text')

        # Media
        news.Video_URL = request.POST.get('Video_URL')

        # File uploads
        if 'Cover_Image' in request.FILES:
            news.Cover_Image = request.FILES['Cover_Image']
        if 'Gallery_Images' in request.FILES:
            news.Gallery_Images = request.FILES['Gallery_Images']
        if 'Document_Attachments' in request.FILES:
            news.Document_Attachments = request.FILES['Document_Attachments']

        try:
            news.save()
            messages.success(request, 'News updated successfully!')
        except Exception as e:
            messages.error(request, f'Error updating news: {str(e)}')

    return redirect('newsList')


# =========================
# JSON FOR VIEW MODAL
# =========================
def newsDetailsJson(request, pk):
    news = get_object_or_404(News_Information, id=pk)

    # Format date and time for display
    publish_date = news.Publish_Date.strftime('%Y-%m-%d') if news.Publish_Date else ''
    publish_time = news.Publish_Time.strftime('%H:%M:%S') if news.Publish_Time else ''
    expiry_date = news.Expiry_Date.strftime('%Y-%m-%d') if news.Expiry_Date else ''

    data = {
        'id': news.id,
        'news_code': news.news_code,
        'News_Title': news.News_Title,
        'News_Short_Summary': news.News_Short_Summary,
        'News_Full_Description': news.News_Full_Description,
        'News_type': news.News_type,

        'category': news.category.category if news.category else '',
        'sub_category': news.sub_category.sub_category if news.sub_category else '',

        'Publish_Date': publish_date,
        'Publish_Time': publish_time,
        'Expiry_Date': expiry_date,
        'Publication_Status': news.Publication_Status,
        'visibility': news.visibility,
        'Featured_News': news.Featured_News,
        'Priority_order': news.Priority_order,
        'Cover_Image': news.Cover_Image.url if news.Cover_Image else '',
        'Image_caption': news.Image_caption,
        'Image_Alt_Text': news.Image_Alt_Text,
        'Gallery_Images': news.Gallery_Images.url if news.Gallery_Images else '',
        'Video_URL': news.Video_URL,
        'Document_Attachments': news.Document_Attachments.url if news.Document_Attachments else '',
    }

    return JsonResponse(data)


# =========================
# ADD NEWS (if needed)
# =========================
@login_required(login_url='accounts/login')
def addNews(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'News added successfully!')
            return redirect('newsList')
    else:
        form = NewsForm()

    return render(request, 'addNews.html', {'form': form})


# =========================
# NEWS DETAIL PAGE (for direct link)
# =========================
def newsDetail(request, pk):
    news = get_object_or_404(News_Information, id=pk)
    return render(request, 'newsDetails.html', {'new1': news})

@login_required(login_url='accounts/login')
def add_News(request):
    categories = Category.objects.all()
    subcategories = Sub_Category.objects.all()
    if request.method == 'POST':
        print("=" * 50)
        print("POST Data Received:")
        for key, value in request.POST.items():
            print(f"{key}: {value}")
        print("FILES:", request.FILES)
        print("=" * 50)

        try:
            form = NewsForm(request.POST, request.FILES)
            if form.is_valid():
                news = form.save()
                print(f"News saved successfully with ID: {news.id}")
                messages.success(request, 'News added successfully!')
                return redirect('newsList')  # Make sure this matches your URL name
            else:
                print("Form errors:", form.errors)
                error_messages = []
                for field, errors in form.errors.items():
                    error_messages.append(f"{field}: {', '.join(errors)}")
                messages.error(request, f'Please correct the errors: {", ".join(error_messages)}')
                return redirect('newsList')
        except Exception as e:
            print(f"Exception in add_News: {str(e)}")
            messages.error(request, f'Error adding news: {str(e)}')
            return redirect('newsList')

    # For GET requests, redirect to news list
    # return redirect('newsList')
    return render(request,'addNews.html', {
        'categories': categories,
        'subcategories': subcategories,
    })

def searchBar(request):
    if request.method == 'GET':  # get = Get => True
        query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
        if query:  # True
            news = News_Information.objects.filter(News_Title__icontains=query)  # 999 = 4 records found
            return render(request, 'searchbar.html', {"news": news})
        else:
            print("No Products Found to show in the Database")
            return render(request, 'searchbar.html', {})