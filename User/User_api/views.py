from User.models import user
from .serializer import userserializer
from rest_framework.response import Response
from rest_framework.decorators import api_view


@api_view(['GET',"POST"])
def all_users(request):

    if request.method=='POST':
        
        serialzer=userserializer(data=request.data)
       
        if serialzer.is_valid():
            # serialzer.validate(request.data)
            serialzer.save()
            return Response(serialzer.data, status=201)
        return Response(serialzer.errors, status=400)
    

    # If the request method is GET, retrieve all users
    # and return them as a JSON response
    
    Users = user.objects.all()
    serialzer=userserializer(Users, many=True)
    return Response(serialzer.data, status=200)    

@api_view(['GET','PUT','DELETE'])
def user_detail(request,pk):
    if request.method=='GET':
        User_dtl = user.objects.get(pk=pk)
        serialzer=userserializer(User_dtl)
        return Response(serialzer.data, status=200)  

    if request.method=='PUT':
        instance=user.objects.get(pk=pk)
        serializer=userserializer(data=request.data,instance=instance)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status="200")
        return Response(serializer.errors,status=400)
    
    if request.method=='DELETE':
        try:
            user_dtl=user.objects.get(pk=pk)
            serializer=userserializer(user_dtl)
        except user.DoesNotExist:
            return Response(status=404)
        
        user_dtl.delete()
        return Response(serializer.data['username'], status=200)

      