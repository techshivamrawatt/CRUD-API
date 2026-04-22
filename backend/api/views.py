from django.shortcuts import render
from .models import Students
from .serializers import StudentsSerializer
from rest_framework.renderers import JSONRenderer
from rest_framework.parsers import JSONParser
from django.http import HttpResponse
from rest_framework.response import Response
import io
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
@method_decorator(csrf_exempt, name='dispatch')
class Student_Api(View):
    def get(self, request, *args, **kwargs):
        # json_data = request.body
        # stream = io.BytesIO(json_data)
        # python_data = JSONParser().parse(stream)
        # id = python_data.get('id')
        id = request.GET.get('id')
        if id is not None:
            stu = Students.objects.get(id=id)
            serializer = StudentsSerializer(stu)
            json_data = JSONRenderer().render(serializer.data)
            return HttpResponse(json_data, content_type='application/json')
        stu = Students.objects.all()
        serializer = StudentsSerializer(stu, many=True)
        json_data = JSONRenderer().render(serializer.data)
        return HttpResponse(json_data, content_type='application/json')    

    def post(self, request, *args, **kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data) 
        python_data =  JSONParser().parse(stream)
        serializer = StudentsSerializer(data=python_data)
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'Data is created successfull!'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type='application/json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data, content_type='application/json')

    def put(self, request, *args, **kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        stu = Students.objects.get(id=id)
        serializer = StudentsSerializer(stu, python_data) 
        if serializer.is_valid():
            serializer.save()
            res = {'msg':'Update successfull'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type='application/json')
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data, content_type='application/json')

    def delete(self, request, *args, **kwargs):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        stu = Students.objects.get(id=id)
        stu.delete()
        res = {'msg':'delete successfull'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type='application/json')            
