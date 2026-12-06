#
# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib.auth.hashers import make_password
# from django.contrib import messages
# from django.contrib.auth import authenticate, login, logout
# from .utils import send_otp
#
# # Temporary OTP storage
# otp_storage = {}
#
# # ---------------- Register View ----------------
# def register_view(request):
#     if request.method == "POST":
#         phone = request.POST.get("phone")
#         password = request.POST.get("password")
#
#         # Prepend country code
#         if not phone.startswith("+"):
#             phone = "+91" + phone
#
#         if User.objects.filter(username=phone).exists():
#             messages.error(request, "Phone number already registered.")
#             return redirect("register")
#
#         # Save in session temporarily
#         request.session['temp_user'] = {'phone': phone, 'password': password}
#
#         # Send OTP
#         otp = send_otp(phone)
#         if otp is None:
#             messages.error(request, "Failed to send OTP. Check Twilio settings.")
#             return redirect("register")
#
#         otp_storage[phone] = otp
#         messages.success(request, f"OTP sent to {phone}")
#         return redirect("verify_otp")
#
#     return render(request, "account/register.html")
#
# # ---------------- OTP Verification ----------------
# def verify_otp_view(request):
#     temp_user = request.session.get('temp_user')
#     if not temp_user:
#         return redirect("register")
#
#     phone = temp_user['phone']
#
#     if request.method == "POST":
#         entered_otp = request.POST.get("otp")
#
#         if str(otp_storage.get(phone)) == entered_otp:
#             # OTP correct, create user
#             User.objects.create(
#                 username=phone,
#                 password=make_password(temp_user['password']),
#                 email=""
#             )
#             # Clean up
#             otp_storage.pop(phone)
#             request.session.pop('temp_user')
#
#             messages.success(request, "OTP Verified Successfully! You can now login.")
#             return redirect("login")
#         else:
#             messages.error(request, "Invalid OTP. Try again.")
#             return redirect("verify_otp")
#
#     return render(request, "account/verify_otp.html")
#
# # ---------------- Login ----------------
# def login_view(request):
#     if request.method == "POST":
#         phone = request.POST.get("phone")
#         password = request.POST.get("password")
#
#         if not phone.startswith("+"):
#             phone = "+91" + phone
#
#         user = authenticate(username=phone, password=password)
#         if user:
#             login(request, user)
#             return redirect("sos_dashboard")
#         else:
#             messages.error(request, "Invalid phone number or password.")
#             return redirect("login")
#
#     return render(request, "account/login.html")
#
# # ---------------- Logout ----------------
# def logout_view(request):
#     logout(request)
#     return redirect("login")
#
#
# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib.auth.hashers import make_password
#
#
# # Temporary OTP storage (for demo purposes)
# otp_storage = {}
#
# def verify_otp_view(request):
#     temp_user = request.session.get('temp_user')
#     if not temp_user:
#         return redirect("register")
#
#     context = {}  # for alert messages
#
#     if request.method == "POST":
#         entered_otp = request.POST.get("otp")
#         phone = temp_user['phone']
#
#         if str(otp_storage.get(phone)) == entered_otp:
#             # OTP correct, create user
#             User.objects.create(
#                 username=phone,
#                 password=make_password(temp_user['password']),
#                 email=""
#             )
#
#             # Clean up
#             otp_storage.pop(phone)
#             request.session.pop('temp_user')
#
#             # Pass success message to dashboard
#             context['success_message'] = "✅ OTP verified successfully!"
#
#             # Render dashboard directly with alert
#             return render(request, "account/sos_dashboard.html", context)
#
#         else:
#             # OTP wrong
#             context['error_message'] = "❌ Invalid OTP. Please try again."
#
#     return render(request, "account/verify_otp.html", context)
#
# def sos_dashboard_view(request):
#     return render(request, "account/sos_dashboard.html")
#
#

from twilio.rest import Client
from django.core.files.storage import default_storage
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt

from .utils import send_otp

# Temporary OTP storage
otp_storage = {}

# ---------------- Register View ----------------
def register_view(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        if not phone.startswith("+"):
            phone = "+91" + phone

        if User.objects.filter(username=phone).exists():
            return render(request, "account/register.html", {"error_message": "Phone number already registered."})

        # Save in session temporarily
        request.session['temp_user'] = {'phone': phone, 'password': password}

        # Send OTP
        otp = send_otp(phone)
        if otp is None:
            return render(request, "account/register.html", {"error_message": "Failed to send OTP. Check Twilio settings."})

        otp_storage[phone] = otp
        return redirect("verify_otp")

    return render(request, "account/register.html")

# ---------------- OTP Verification ----------------

# def verify_otp_view(request):
#     temp_user = request.session.get('temp_user')
#     if not temp_user:
#         return redirect("register")
#
#     context = {}
#
#     if request.method == "POST":
#         entered_otp = request.POST.get("otp")
#         phone = temp_user['phone']
#
#         # ✅ Add this block here, after user submits OTP
#         if str(otp_storage.get(phone)) == entered_otp:
#             # Create the user
#             user = User.objects.create(
#                 username=phone,
#                 password=make_password(temp_user['password']),
#                 email=""
#             )
#
#             # Clean up session & OTP storage
#             otp_storage.pop(phone)
#             request.session.pop('temp_user')
#
#             # Automatically log the user in
#             login(request, user)
#
#             # Pass success message to dashboard
#             context['success_message'] = "✅ OTP verified successfully!"
#
#             # Render the dashboard directly
#             # return render(request, "account/sos_dashboard.html", context)
#             return redirect("sos_dashboard")
#
#         else:
#             context['error_message'] = "❌ Invalid OTP. Please try again."
#
#     return render(request, "account/verify_otp.html", context)
# from django.contrib.auth import login
#
# def verify_otp_view(request):
#     temp_user = request.session.get('temp_user')
#     if not temp_user:
#         return redirect("register")
#
#     context = {}
#
#     if request.method == "POST":
#         entered_otp = request.POST.get("otp")
#         phone = temp_user['phone']
#
#         if str(otp_storage.get(phone)) == entered_otp:
#             # OTP correct, create user
#             user = User.objects.create(
#                 username=phone,
#                 password=make_password(temp_user['password']),
#                 email=""
#             )
#
#             # Clean up
#             otp_storage.pop(phone)
#             request.session.pop('temp_user')
#
#             # Automatically log in the user
#             login(request, user)
#
#             # Redirect to dashboard
#             return redirect("sos_dashboard")
#
#         else:
#             context['error_message'] = "❌ Invalid OTP. Please try again."
#
#     return render(request, "account/verify_otp.html", context)
#
#
# # ---------------- Login ----------------
#
# def login_view(request):
#     if request.method == "POST":
#         phone = request.POST.get("phone")
#         password = request.POST.get("password")
#
#         if not phone.startswith("+"):
#             phone = "+91" + phone
#
#         user = authenticate(username=phone, password=password)
#         if user:
#             login(request, user)
#             return redirect("sos_dashboard")
#         else:
#             # Invalid credentials
#             return render(request, "account/login.html", {"error_message": "Invalid phone number or password."})
#
#     return render(request, "account/login.html")
#
# # ---------------- Logout ----------------
# def logout_view(request):
#     logout(request)
#     return redirect("login")
#
# # ---------------- Dashboard ----------------
# def sos_dashboard_view(request):
#     return render(request, "account/sos_dashboard.html")
#
# from django.shortcuts import render
#
# # Dashboard view
# def sos_dashboard(request):
#     return render(request, 'sos_dashboard.html')
#
# # Settings page view
# def settings_view(request):
#     return render(request, 'settings.html')
#
# def location_view(request):
#     return render(request, 'location.html')
#
from django.shortcuts import render, redirect
# from django.contrib.auth import login, logout, authenticate
# from django.contrib.auth.models import User
# from django.contrib.auth.hashers import make_password
# from django.shortcuts import render, redirect
# from .models import EmergencyContact
# from .forms import EmergencyContactForm
# from django.contrib.auth.decorators import login_required
#
#
# # ---------------- OTP Verification ----------------
# def verify_otp_view(request):
#     temp_user = request.session.get('temp_user')
#     if not temp_user:
#         return redirect("register")
#
#     context = {}
#
#     if request.method == "POST":
#         entered_otp = request.POST.get("otp")
#         phone = temp_user['phone']
#
#         if str(otp_storage.get(phone)) == entered_otp:
#             # Create user
#             user = User.objects.create(
#                 username=phone,
#                 password=make_password(temp_user['password']),
#                 email=""
#             )
#
#             # Clear session + otp
#             otp_storage.pop(phone)
#             request.session.pop('temp_user')
#
#             # Auto login
#             login(request, user)
#
#             # Redirect to dashboard
#             return redirect("sos_dashboard")
#
#         context['error_message'] = "❌ Invalid OTP. Try again."
#
#     return render(request, "account/verify_otp.html", context)
#
#
# # ---------------- Login ----------------
# def login_view(request):
#     if request.method == "POST":
#         phone = request.POST.get("phone")
#         password = request.POST.get("password")
#
#         if not phone.startswith("+"):
#             phone = "+91" + phone
#
#         user = authenticate(username=phone, password=password)
#         if user:
#             login(request, user)
#             return redirect("sos_dashboard")
#
#         return render(request, "account/login.html", {
#             "error_message": "Invalid phone number or password."
#         })
#
#     return render(request, "account/login.html")
#
#
# # ---------------- Logout ----------------
# def logout_view(request):
#     logout(request)
#     return redirect("login")
#
#
# # ---------------- Dashboard ----------------
# def sos_dashboard_view(request):
#     return render(request, "account/sos_dashboard.html")
#
#
# # ---------------- Settings Page ----------------
# def settings_view(request):
#     return render(request, "account/settings.html")
#
#
# # ---------------- Location Page ----------------
# def location_view(request):
#     return render(request, "account/location.html")
#
# def instructions_view(request):
#     return render(request, "account/instructions.html")
#
# @login_required
# def add_contact_view(request):
#     contacts = EmergencyContact.objects.filter(user=request.user)
#
#     if contacts.count() >= 5:
#         limit_reached = True
#     else:
#         limit_reached = False
#
#     if request.method == "POST":
#         if limit_reached:
#             return render(request, "add_contact.html", {
#                 "form": EmergencyContactForm(),
#                 "contacts": contacts,
#                 "limit_reached": True
#             })
#
#         form = EmergencyContactForm(request.POST)
#         if form.is_valid():
#             new_contact = form.save(commit=False)
#             new_contact.user = request.user
#             new_contact.save()
#             return redirect("view_contacts")
#     else:
#         form = EmergencyContactForm()
#
#     return render(request, "add_contact.html", {
#         "form": form,
#         "contacts": contacts,
#         "limit_reached": limit_reached
#     })
#
#
# @login_required
# def view_contacts_view(request):
#     contacts = EmergencyContact.objects.filter(user=request.user)
#     return render(request, "view_contacts.html", {"contacts": contacts})

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from .models import EmergencyContact
from .forms import EmergencyContactForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
import json


# ---------------- OTP Verification ----------------
def verify_otp_view(request):
    temp_user = request.session.get('temp_user')
    if not temp_user:
        return redirect("register")

    context = {}

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        phone = temp_user['phone']

        if str(otp_storage.get(phone)) == entered_otp:
            user = User.objects.create(
                username=phone,
                password=make_password(temp_user['password']),
                email=""
            )

            otp_storage.pop(phone)
            request.session.pop('temp_user')

            login(request, user)
            return redirect("sos_dashboard")

        context['error_message'] = "❌ Invalid OTP. Try again."

    return render(request, "account/verify_otp.html", context)


# ---------------- Login ----------------
def login_view(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        if not phone.startswith("+"):
            phone = "+91" + phone

        user = authenticate(username=phone, password=password)
        if user:
            login(request, user)
            return redirect("sos_dashboard")

        return render(request, "account/login.html", {
            "error_message": "Invalid phone number or password."
        })

    return render(request, "account/login.html")


# ---------------- Logout ----------------
def logout_view(request):
    logout(request)
    return redirect("login")


# ---------------- Dashboard ----------------
def sos_dashboard_view(request):
    return render(request, "account/sos_dashboard.html")


# ---------------- Settings ----------------
def settings_view(request):
    return render(request, "account/settings.html")


# ---------------- Location ----------------
def location_view(request):
    return render(request, "account/location.html")


# ---------------- Instructions ----------------
def instructions_view(request):
    return render(request, "account/instructions.html")


# ---------------- Add Contact ----------------
@login_required
def add_contact_view(request):
    contacts = EmergencyContact.objects.filter(user=request.user)
    limit_reached = contacts.count() >= 5

    if request.method == "POST":
        if limit_reached:
            return render(request, "account/add_contact.html", {
                "form": EmergencyContactForm(),
                "contacts": contacts,
                "limit_reached": True
            })

        form = EmergencyContactForm(request.POST)
        if form.is_valid():
            new_contact = form.save(commit=False)
            new_contact.user = request.user
            new_contact.save()
            return redirect("view_contacts")
    else:
        form = EmergencyContactForm()

    return render(request, "account/add_contact.html", {
        "form": form,
        "contacts": contacts,
        "limit_reached": limit_reached
    })


# ---------------- View Contacts ----------------
@login_required
def view_contacts_view(request):
    contacts = EmergencyContact.objects.filter(user=request.user)
    return render(request, "account/view_contacts.html", {"contacts": contacts})

def delete_contact(request):
    # Your code to delete a contact
    # return render(request, "account/deletecontact.html")
    return render(request, "account/deletecontact.html")


def edit_sos(request):
    # Here you can handle the SOS message logic
    return render(request, "account/edit_sos.html")

def rate_us(request):
    # Render the templates for "Rate Us"
    return render(request, "account/rate_us.html")


def save_location(request):
    if request.method == "POST":
        data = json.loads(request.body)

        name = data.get("location_name")
        lat = data.get("lat")
        lng = data.get("lng")

        EmergencyContact.objects.update_or_create(
            user=request.user,
            defaults={
                "location_name": name,
                "location": f"{lat},{lng}"
            }
        )

        return JsonResponse({"status": "success"})


# def save_location(request):
#     if request.method == "POST":
#         data = json.loads(request.body)
#         location_name = data.get("location_name")
#         lat = data.get("lat")
#         lng = data.get("lng")
#
#         EmergencyContact.objects.create(
#             user=request.user,
#             name="",        # empty because this row is for locations only
#             phone="",       # empty
#             location_name=location_name,
#             location=f"{lat},{lng}"
#         )
#
#         return JsonResponse({"status": "success"})



@csrf_exempt
@login_required
def save_location(request):
    if request.method == "POST":
        data = json.loads(request.body)

        location_name = data.get("location_name")
        lat = data.get("lat")
        lng = data.get("lng")

        # Save or update for logged-in user
        EmergencyContact.objects.update_or_create(
            user=request.user,
            location_name=location_name,
            defaults={
                "lat": lat,
                "lng": lng
            }
        )

        return JsonResponse({"status": "success"})




@login_required
def get_locations(request):
    # Fetch all locations for the logged-in user that have a location name
    locations = EmergencyContact.objects.filter(user=request.user)\
                .exclude(location_name__isnull=True)\
                .exclude(lat__isnull=True, lng__isnull=True)

    data = []
    for loc in locations:
        data.append({
            "location_name": loc.location_name,
            "lat": float(loc.lat),
            "lng": float(loc.lng)
        })

    return JsonResponse({"locations": data})

import os


@csrf_exempt
@login_required
def upload_sos(request):
    if request.method == "POST":
        user_id = request.POST.get("user", None)
        latitude = request.POST.get("latitude")
        longitude = request.POST.get("longitude")
        file = request.FILES.get("sos_media")

        if not user_id:
            return JsonResponse({"status": "error", "message": "User not specified"})

        # user = request.user
        from django.contrib.auth.models import User

        user_id = request.POST.get("user")
        user = User.objects.filter(id=user_id).first()
        if not user:
            return JsonResponse({"status": "error", "message": "User not found"})

        # Fetch emergency contacts from database
        contacts = EmergencyContact.objects.filter(user=user)
        # contacts = EmergencyContact.objects.filter(user=user)

        # if file:
        #     # Save file
        #     folder = f"sos_uploads/{user_id}/"
        #     os.makedirs(default_storage.path(folder), exist_ok=True)
        #     file_path = default_storage.save(folder + file.name, file)
        #     file_url = default_storage.url(file_path)
        #
        #     # Twilio setup
        #     account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        #     auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        #     twilio_number = os.getenv("TWILIO_PHONE_NUMBER")
        #
        #     client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
        #
        #     message_body = f"🚨 SOS Alert! Emergency! I'm in danger. I need immediate help. My location: https://maps.google.com/?q={latitude},{longitude}"
        #     # account_sid = 'AC4132d6db5a1f5724343ba8b153092a1d'
        #     # auth_token = auth_token
        #     # client = Client(account_sid, auth_token)
        #     client = Client("AC4132d6db5a1f5724343ba8b153092a1d", "c2e82f0c532859804102a462a708c561")
        #
        #     message = client.messages.create(
        #         from_='+12394267483',
        #         body=message_body,
        #         to='+919740710208'
        #     )
        #     print(message.sid)
        #     print(message_body)
        #     for contact in contacts:
        #         try:
        #             client.messages.create(
        #                 body=message_body,
        #                 from_=twilio_number,
        #                 to=contact.phone
        #             )
        #         except Exception as e:
        #             print(f"Failed to send SMS to {contact.phone}: {str(e)}")
        #
        #     return JsonResponse({"status": "success", "url": file_url})
        # else:
        #     return JsonResponse({"status": "error", "message": "No file received"})
        file_url = None

        if file:
            folder = f"sos_uploads/{user_id}/"
            os.makedirs(default_storage.path(folder), exist_ok=True)
            file_path = default_storage.save(folder + file.name, file)
            file_url = default_storage.url(file_path)

        # Twilio setup
        client = Client("AC4132d6db5a1f5724343ba8b153092a1d", "c2e82f0c532859804102a462a708c561")

        message_body = f"🚨 SOS Alert! Emergency! I'm in danger. My location: https://maps.google.com/?q={latitude},{longitude}"

        # Send to your number (test)
        client.messages.create(
            from_='+12394267483',
            body=message_body,
            to='+919740710208'
        )

        # Send to contacts
        for contact in contacts:
            try:
                client.messages.create(
                    body=message_body,
                    from_='+12394267483',
                    to=contact.phone
                )
            except Exception as e:
                print(f"Failed: {str(e)}")

        return JsonResponse({"status": "success"})


    return JsonResponse({"status": "error", "message": "Invalid method"})
