from django.shortcuts import render
from django.http import HttpResponse,HttpRequest,request,JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import *

# Create your views here.
@csrf_exempt
def create_problem(request):
    if request.method =='POST':
        
        try:
            data = json.loads(request.body)
            
            problem = Problem.objects.create(
                name=data['name'],
                description=data['description'],
                symptoms=data['symptoms'],
                common_causes=data['common_causes'],
                severity=data['severity'],
                prevention=data['prevention']
            )
            
            return JsonResponse({
                'message': 'Problem created successfully',
                'id': problem.id,
                'name': problem.name
            }, status=201)

        except (json.JSONDecodeError, KeyError, TypeError):
            return JsonResponse({
                'error': 'Invalid data'
            }, status=400)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

def get_problems(request):

    if request.method == 'GET':

        problems = Problem.objects.all()

        data = []

        for problem in problems:
            data.append({
                'id': problem.id,
                'name': problem.name,
                'description': problem.description,
                'symptoms': problem.symptoms,
                'common_causes': problem.common_causes,
                'severity': problem.severity,
                'prevention': problem.prevention,
                'created_at': problem.created_at
            })

        return JsonResponse({
            'problems': data
        }, status=200)

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)
