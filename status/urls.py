from django.urls import path
from status import views

urlpatterns = [
    # path('',views.statusData)
    # path('',views.StatusList.as_view())

    # path('',views.ListofStatus.as_view()),
    # path('<int:id>',views.StatusDetails.as_view()),
    # path('create',views.AddViewStatus.as_view()),
    # path('update/<int:id>',views.updateStatus.as_view()),
    # path('delete/<int:id>',views.DeleteStatus.as_view())

    # path for classes using  mixins
    path('',views.StatusCreate.as_view()),
    path('<int:id>',views.StatusRetriveDeleteUpdate.as_view())
]