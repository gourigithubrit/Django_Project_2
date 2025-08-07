from django.shortcuts import render
from customapiapp.models import flight_info
from customapiapp.serializers import Flight_info_Serializer
from django.http import JsonResponse 
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def index(request,id=0):
    if request.method == 'GET':                                         #get data from database to Json formate
        flights_data = flight_info.objects.all()
        new_flight_data = Flight_info_Serializer(flights_data,many=True) # Serialing the data
        return JsonResponse(new_flight_data.data,safe=False)
    elif request.method == 'POST':
        flightsinfo = JSONParser().parse(request)
        new_flight_data = Flight_info_Serializer(data=flightsinfo)
        if new_flight_data.is_valid():
            new_flight_data.save()
            return JsonResponse("Record Added Succesfully",safe=False)
        #Collect the details from postman using JSONparser()
        #Collect the old data present in database based on the unique id 
        # Send  old and new data to serializable class from updation
        # Check the updation data is valid or not if it is value  save the data
    elif request.method == 'PUT' :
        flightsinfo = JSONParser().parse(request)
        flight_old_data = flight_info.objects.get(id = flightsinfo['id'])
        new_flight_data = Flight_info_Serializer(flight_old_data,data = flightsinfo)
        if new_flight_data.is_valid():
            new_flight_data.save()
            return JsonResponse("Record updated Succefully",safe=False)
    elif request.method == 'DELETE':
        flight_old_data = flight_info.objects.get(id=id)
        flight_old_data.delete()
        return JsonResponse("Record Deleted Successfully",safe = False)
    

    
        