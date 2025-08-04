from urllib import request
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from home.models import Person
from home.serializers import PeopleSerializer #we used home.serializers because serializers is a files located in home folder

@api_view(['GET','POST'])
def index(request):
    courses={
        "course_name":"Python",
        "learn":['flask','django','Tornado','fastapi']
    }
    if request.method=='GET':
        print("YOU HIT GET METHOD")
    elif request.method=='POST':
        print("YOU HIT POST METHOD")
        data=request.data
        print(data)
    return Response(courses)
# Create your views here.

# @api_view(['GET','POST','PUT','DELETE'])
# def person(request):
#     if request.method=='GET':
#         objs=Person.objects.all()#fetcheas all the records present in person table
#         serializer=PeopleSerializer(objs,many=True)#we set many=True because there can be more than one records and here we are serializing records present in person table to convert it into JSON format
#         return Response(serializer.data)#return json array to the client
#     elif request.method=='POST':
#         #data=request.data
#         serializer=PeopleSerializer(data=request.data)
#         if serializer.is_valid():# check whether the incoming data fits in the person model rules
#             serializer.save()#if valid saved into the database
#             return Response(serializer.data)
#         return Response(serializer.errors)
#     elif request.method == 'PUT':
#         # Update existing Person: expect identifier (e.g., 'id') in request.data
#         pk = request.data.get('id') 
#         if not pk:
#             return Response(
#                 {'detail': 'Missing "id" for PUT update.'},
#             )
#         try:
#             person_obj = Person.objects.get(pk=pk)
#         except Person.DoesNotExist:
#             return Response({'detail': 'Person not found.'}, status=status.HTTP_404_NOT_FOUND)

#         # Full update semantics: all required fields must be provided
#         serializer = PeopleSerializer(person_obj, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)  # 200 OK
#         return Response(serializer.errors)
#     else:
#         pk = request.data.get('id') 
#         if not pk:
#             return Response(
#                 {'detail': 'Missing "id" for Deleting records.'},
#             )
#         try:
#             person_obj = Person.objects.get(pk=pk)
#         except Person.DoesNotExist:
#             return Response({'detail': 'Person not found.'}, status=status.HTTP_404_NOT_FOUND)
#         person_obj.delete()
#         return Response({"msg":"record has been deleted sucessfully"})

@api_view(['GET'])
def api_get(request):
    persons = Person.objects.all()
    serializer = PeopleSerializer(persons, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def api_create(request):
    serializer = PeopleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['PUT'])
def api_update(request):
    pk = request.data.get('id')
    if not pk:
        return Response({'detail': 'Missing "id" for update.'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        person = Person.objects.get(pk=pk)
    except Person.DoesNotExist:
        return Response({'detail': 'Person not found.'}, status=status.HTTP_404_NOT_FOUND)

    serializer = PeopleSerializer(person, data=request.data)  # full update
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def api_delete(request):
    pk = request.data.get('id')
    if not pk:
        return Response({'detail': 'Missing "id" for delete.'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        person = Person.objects.get(pk=pk)
    except Person.DoesNotExist:
        return Response({'detail': 'Person not found.'}, status=status.HTTP_404_NOT_FOUND)
    person.delete()
    return Response({'msg': 'Record deleted successfully'}, status=status.HTTP_204_NO_CONTENT)