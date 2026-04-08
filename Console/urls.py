# from django.urls import path
# from .import views
# urlpatterns = [
#     path('',views.showAllnews,name='showNews'),
#     path('news1/<int:pk>',views.news_details,name='news_details'),
#     path('addNews/',views.addNewsDetails,name='AddNews'),
#     path('updateNews/<int:pk>',views.updateNews,name='UpdateNews'),
#     path('deleteNews/<int:pk>',views.deleteNews,name='DeleteNews'),
#
# # News List View
#     path('newsList/', views.newsList, name='newsList'),
#
#     # Modal Delete
#     path('newsDelete/<int:id>/', views.newsDelete, name='newsDelete'),
#
#     # Modal Edit
#     path('EditNews/<int:pk>/', views.EditNews, name='EditNews'),
#
#     # AJAX JSON for View Modal
#     path('newsJson/<int:pk>/', views.newsDetailsJson, name='newsDetailsJson'),
#
#     # Optional: News Detail Page (for direct link if needed)
#     path('newsDetail/<int:pk>/', views.newsDetail, name='News_Details'),
#
#     path('add_News', views.add_News, name='add_News'),
#
#     path('search/',views.searchBar,name='search'),
# ]


from django.urls import path
from .import views
urlpatterns=[
    path('',views.showAllnews,name='showNews'),
    path("News/<int:pk>/",views.news,name='News_Details'),
    path('addNews',views.addNewsDetails,name='addNews'),
    path('updateNews/<int:pk>/',views.updateNewsDetails,name='updateNews'),
    path('deleteNews/<int:pk>/',views.deleteNewsDetails,name='deleteNews'),


    # News List View
    path('newsList/', views.newsList, name='newsList'),

    # Modal Delete
    path('newsDelete/<int:id>/', views.newsDelete, name='newsDelete'),

    # Modal Edit
    path('EditNews/<int:pk>/', views.EditNews, name='EditNews'),

    # AJAX JSON for View Modal
    path('newsJson/<int:pk>/', views.newsDetailsJson, name='newsDetailsJson'),

    # Optional: News Detail Page (for direct link if needed)
    path('newsDetail/<int:pk>/', views.newsDetail, name='News_Details'),

    path('add_News', views.add_News, name='add_News'),

    path('search/',views.searchBar,name='search'),
]