# from django.shortcuts import render

# # Create your views here.


# from django.views import View   
# from .form import UserForm
# from django.http import HttpResponseRedirect,JsonResponse
# from django.urls import reverse     
# from .tasks import send_welcome_emai  # Import the task
# from .models import user

# class signup(View):
#     def get(self, request):
#         form = UserForm()
#         return render(request, 'Users/form.html', {'form': form})

#     def post(self, request):
#         form = UserForm(request.POST)
#         if form.is_valid():
#             form.save()
#             try:
#                 user_email = form.cleaned_data['email']
#                 result = send_welcome_emai.delay(user_email)
#                 print(f"TASK ID: {result.id}") 
#                 # Call the task asynchronously
#             except Exception as e:
#                 print(f"not send: {e}")
#             return render(request,"Users/thanks.html") # Redirect to login page after signup
#         return render(request, 'Users/form.html', {'form': form}) 
    
# class allusers(View):
#     def get(self, request):
#         users = user.objects.all().values()
#         print(users)
#         users=list(users)
#         print(users)
#         users_json = {}
#         for use in users:
#             users_json[use['username']] = {    
#                 'email': use['email'],
#                 'password': use['password']
#             }
            

#         return JsonResponse(users_json)
        