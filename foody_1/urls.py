from django.urls import re_path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'foody_1'

urlpatterns = [
    re_path(r"^login/$", auth_views.LoginView.as_view(template_name="foody_1/login.html"),name='login'),
    re_path(r"^northindian/$", views.NorthIndianView.as_view(), name="northindian"),
    re_path(r"^southindian/$", views.SouthIndianView.as_view(), name="southindian"),
    re_path(r"^italian/$", views.ItalianView.as_view(), name="italian"),
    re_path(r"^chinese/$", views.ChineseView.as_view(), name="chinese"),
    re_path(r"^continental/$", views.ContinentalView.as_view(), name="continental"),
    re_path(r"^fastfood/$", views.FastFoodView.as_view(), name="fastfood"),
    re_path(r"^beverages/$", views.beveragesView.as_view(), name="bev"),
    re_path(r"^deserts/$", views.desView.as_view(), name="des"),
    re_path(r"^confused/$", views.ConfusedView.as_view(), name="confused"),
    re_path(r"^logout/$", auth_views.LogoutView.as_view(), name="logout"),
    re_path(r"^signup/$", views.SignUp.as_view(), name="signup"),
    re_path(r"^result/$", views.resultpage, name="result"),


    re_path(r"^confused/happy/$", views.HappyView, name="happy"),
    re_path(r"^confused/angry/$", views.AngryView, name="angry"),
    re_path(r"^confused/dehydrate/$", views.DehydrateView, name="dehydrate"),
    re_path(r"^confused/depress/$", views.DepressiveView, name="depress"),
    re_path(r"^confused/excite/$", views.ExciteView, name="excite"),
    re_path(r"^confused/unwell/$", views.UnwellView, name="unwell"),


    re_path(r"^chinese/noodles/$", views.ChineseNoodlesView, name="noodles"),
    re_path(r"^chinese/chillyPaneer/$", views.ChineseChillyPaneerView, name="chillyPaneer"),


    re_path(r"^continental/ham/$", views.ContinentalHamView, name="ham"),
    re_path(r"^continental/springroll/$", views.ContinentalSpringRollView, name="springroll"),



    re_path(r"^northindian/chollebature/$", views.NorthIndianCholleView, name="cholle"),
    re_path(r"^northindian/rajmachawal/$", views.NorthIndianRajmaView, name="rajma"),


    re_path(r"^southindian/dosa/$", views.SouthIndianDosaView, name="dosa"),
    re_path(r"^southindian/idli/$", views.SouthIndianIdliView, name="idli"),


    re_path(r"^italian/garlicbread/$", views.ItalianGarlicView, name="garlic"),
    re_path(r"^italian/pasta/$", views.ItalianPastaView, name="pasta"),



    re_path(r"^fastfood/aalootikki/$", views.FastFoodAalooView, name="aalootikki"),
    re_path(r"^fastfood/vadapao/$", views.FastFoodPaoView, name="vadapao"),


# deserts
    re_path(r"^deserts/icecream/$", views.IcecreamView, name="icecream"),
    re_path(r"^deserts/pastries/$", views.PastriesView, name="pastries"),
    re_path(r"^deserts/chocolates/$", views.ChocolatesView, name="chocolates"),

# beverages
    re_path(r"^beverages/tea/$", views.TeaView, name="tea"),
    re_path(r"^beverages/softdrinks/$", views.softdrinksView, name="softdrinks"),
    re_path(r"^beverages/juices/$", views.juicesView, name="juices"),


    ]
