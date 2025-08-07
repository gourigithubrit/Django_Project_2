from django.shortcuts import render
from status.serializer import StatusSerializer
from status.models import Status
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.views import Response
from rest_framework.generics import ListAPIView,RetrieveAPIView,CreateAPIView,DestroyAPIView,UpdateAPIView,GenericAPIView
from rest_framework.mixins import CreateModelMixin,UpdateModelMixin,DestroyModelMixin,RetrieveModelMixin
from rest_framework import mixins
from rest_framework import generics

# Create your views here.
# def statusData(request):
#     if request.method == 'GET':
#         new_data = Status.objects.all()
#         statusserialize = StatusSerializer(new_data,many=True)
#         return JsonResponse(statusserialize.data,safe=False)
    

# class StatusList(APIView):
#     def get(self,request,**kwargs):
#         qs = Status.objects.all()
#         serialize = StatusSerializer(qs,many=True)
#         return Response(serialize.data)
    
#     def post(self,request,**kwargs):
#         qs = Status.objects.all()
#         serialize = StatusSerializer(qs,many=True)
#         return Response(serialize.data)
    
# class ListofStatus(ListAPIView):
#     queryset = Status.objects.all()
#     serializer_class = StatusSerializer

# class StatusDetails(RetrieveAPIView):
#     queryset = Status.objects.all()
#     serializer_class = StatusSerializer
#     lookup_field = 'id'

# class AddViewStatus(CreateAPIView):
#     queryset = Status.objects.all()
#     serializer_class = StatusSerializer

# class updateStatus(UpdateAPIView):
#     queryset = Status.objects.all()
#     serializer_class = StatusSerializer
#     lookup_field = 'id'

# class DeleteStatus(DestroyAPIView):
#     queryset = Status.objects.all()
#     serializer_class = StatusSerializer
#     lookup_field = 'id'

class StatusCreate(mixins.CreateModelMixin,ListAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer

    def post(self,request, *args , **kwargs):
        return self.create(request, *args , **kwargs)
    
class StatusRetriveDeleteUpdate(mixins.UpdateModelMixin,mixins.RetrieveModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    lookup_field = 'id'

    def get(self,request, *args , **kwargs):
        return self.retrieve(request, *args , **kwargs)

    def put(self,request, *args , **kwargs):
        return self.update(request, *args , **kwargs)
    
    def delete(self,request, *args , **kwargs):
        return self.destroy(request, *args , **kwargs)