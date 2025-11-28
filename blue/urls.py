from django.urls import path
from . import views

# URLパターンを逆引きできるように名前を付ける
app_name = 'blue'

# URLパターンを登録する変数
urlpatterns = [
    # photoアプリへのアクセスはviewsモジュールのIndexViewを実行
    path('', views.IndexView.as_view(), name='index'),
    
    # 写真投稿ページへのアクセスはviewsモジュールのcreatePhotoViewを実行
    path('post/', views.CreateBlueView.as_view(), name='post'),
    
    # 投稿完了ページへのアクセスはviewsモジュールのPostSuccessViewを実行
    path('post_done/',
         views.PostSuccessView.as_view(),
         name='post_done'),
    
    path('blues/<int:category>',
         views.CategoryView.as_view(),
         name = 'blues_cat'
         ),
    
    path('user-list/<int:user>',
         views.UserView.as_view(),
         name = 'user_list'
         ),
    
    path('blue-detail/<int:pk>',
         views.DetailView.as_view(),
         name = 'blue_detail'
         ),
    
    path('mypage/',
         views.MypageView.as_view(),
         name = 'mypage'),
    
    path('blue/<int:pk>/delete/',
         views.BlueDeleteView.as_view(),
         name = 'blue_delete'
         ),
]