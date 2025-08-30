from django.shortcuts import render
from rest_framework.decorators import api_view
from .serializers import studentserializer
from .models import Student
from rest_framework.response import Response   

@api_view(['POST']) 
def task_page(request):
    serializer1 = studentserializer(data=request.data)
    if serializer1.is_valid():
        serializer1.save()
        return Response({"values":serializer1.data})
    return Response("failed")

# @api_view is a function based view decorator in DRF.

# in django rest framework(DRF) the many=True parameter is used when
#  serializing multiple objects 
# instead of a single object
 
@api_view(['GET'])
def task_view(request):
    students = Student.objects.all() 
    serializer = studentserializer(students, many=True)  
    return Response(serializer.data)

@api_view(['PUT'])
def task_update(request, task_id):
    task = Student.objects.get(id=task_id)
    serializer = studentserializer(task, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Student updated successfully",
                         "data": serializer.data})
    return Response({'errors': serializer.errors})

@api_view(['DELETE'])
def task_delete(request, task_id):
    task = Student.objects.get(id=task_id)
    task.delete()
    return Response({'message': 'Task deleted successfully'})


































###############akhil
# @api_view(['POST'])
# # @permission_classes([IsAuthenticated])
# def task_create(request):
#     data = request.data.copy()  # Make the data mutable
#     data['user'] = request.user.id  # Set the user to the logged-in user
#     print(data,"///////////////////////////////")
#     serializer = studentserializer(data=data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=201)
#     return Response(serializer.errors,status=400)
