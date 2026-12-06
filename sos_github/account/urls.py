# from django.urls import path
# from .import views
# from django.urls import path
# from . import views
#
# urlpatterns = [
#     path('register/',views.register_view,name='register'),
#     path('login/', views.login_view, name='login'),
#
# ]
#
# urlpatterns = [
#     # path('register/', views.register_view, name='register'),
#     # path('login/', views.login_view, name='login'),  # <-- Make sure this exists
#     # path('verify/<int:user_id>/', views.verify_email, name='verify_email'),
#     path("register/", views.register_view, name="register"),
#     path("login/", views.login_view, name="login"),
#     path("logout/", views.logout_view, name="logout"),
#     path("home/", views.home_view, name="home"),
# ]
from django.urls import path
from . import views

# urlpatterns = [
#     path("register/", views.register_view, name="register"),
#     path("verify-otp/", views.verify_otp_view, name="verify_otp"),  # OTP verification
#     path("login/", views.login_view, name="login"),
#     path("logout/", views.logout_view, name="logout"),
#     # path("home/", views.home_view, name="home"),
# path("dashboard/", views.sos_dashboard_view, name="sos_dashboard"),
# path('dashboard/settings/', views.settings_view, name='settings'),
# path("dashboard/location/", views.location_view, name="location"),
# path("dashboard/instructions/", views.instructions_view, name="instructions"),
# path("dashboard/add-contact/", views.add_contact_view, name="add_contact"),
# path("dashboard/view-contacts/", views.view_contacts_view, name="view_contacts"),
#
# ]
# from django.urls import path
# from . import views
#
# urlpatterns = [
#     path("register/", views.register_view, name="register"),
#     path("verify-otp/", views.verify_otp_view, name="verify_otp"),
#     path("login/", views.login_view, name="login"),
#     path("logout/", views.logout_view, name="logout"),
#     path("dashboard/", views.sos_dashboard_view, name="sos_dashboard"),
#     path("dashboard/settings/", views.settings_view, name="settings"),
#     path("dashboard/location/", views.location_view, name="location"),
#     path("dashboard/instructions/", views.instructions_view, name="instructions"),
#     path("add-contact/", views.add_contact_view, name="add_contact"),
#     path("view-contacts/", views.view_contacts_view, name="view_contacts"),
#     path('delete-contact/', views.deletecontact, name='deletecontact'),  #
#     path('edit-sos/', views.edit_sos, name='edit_sos'),
#     path('rate-us/', views.rate_us, name='rate_us'),
# ]
#
#
from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register_view, name="register"),
    path("verify-otp/", views.verify_otp_view, name="verify_otp"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Dashboard and subpages
    path("dashboard/", views.sos_dashboard_view, name="sos_dashboard"),
    path("dashboard/settings/", views.settings_view, name="settings"),
    path("dashboard/location/", views.location_view, name="location"),
    path("dashboard/instructions/", views.instructions_view, name="instructions"),

    # Contacts
    path("add-contact/", views.add_contact_view, name="add_contact"),
    path("view-contacts/", views.view_contacts_view, name="view_contacts"),
    path("delete-contact/", views.delete_contact, name="deletecontact"),  # ✅ Name matches templates

    # Other features
    path("edit-sos/", views.edit_sos, name="edit_sos"),
    path("rate-us/", views.rate_us, name="rate_us"),
    path("save-location/", views.save_location, name="save_location"),
    path("get-locations/", views.get_locations, name="get_locations"),
    path("upload_sos/", views.upload_sos, name="upload_sos"),


]
