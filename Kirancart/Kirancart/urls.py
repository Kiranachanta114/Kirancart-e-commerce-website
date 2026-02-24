"""
URL configuration for Kirancart project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from category import views as category_views
from Nikcart import views as nik_views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    # homepage
    path('', category_views.home, name='home'),

    path('category/<slug:slug>/',
         category_views.subcategory_list,
         name='subcategory_list'),

    path('subcategory/<slug:slug>/',
         category_views.product_list,
         name='product_list'),

    path('product/<slug:slug>/',
         category_views.product_detail,
         name='product_detail'),

    path('add-to-cart/<int:product_id>/',
         category_views.add_to_cart,
         name='add_to_cart'),

    path('cart/', category_views.cart_view, name='cart'),

    path('remove/<int:product_id>/',
         category_views.remove_from_cart,
         name='remove_from_cart'),

    path('cart/update/<int:product_id>/<str:action>/',
         category_views.update_cart,
         name='update_cart'),

    path('checkout/', category_views.checkout, name='checkout'),

    path('order-success/',
         category_views.order_success,
         name='order_success'),

    # auth system
    path('accounts/', include('django.contrib.auth.urls')),

    path('my-orders/',
     category_views.my_orders,
     name='my_orders'),

   path('order/<int:order_id>/',
     category_views.order_detail,
     name='order_detail'),
   
   path('search/',
     category_views.search_products,
     name='search_products'),

  path('wishlist/', category_views.wishlist_view, name='wishlist'),

  path('wishlist/add/<int:product_id>/',
     category_views.add_to_wishlist,
     name='add_to_wishlist'),

  path('wishlist/remove/<int:product_id>/',
     category_views.remove_from_wishlist,
     name='remove_from_wishlist'),

 path('review/<slug:product_slug>/',
     category_views.add_review,
     name='add_review'),

path('signup/', category_views.signup, name='signup'),

path('profile/', category_views.profile, name='profile'),

]

# media serving
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)
