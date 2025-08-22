from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from django.http import JsonResponse
from .models import ProcessSnapshot, Process, APIKey
from .serializers import ProcessDataSerializer, ProcessSnapshotSerializer

def authenticate_api_key(request):
    api_key = request.headers.get('X-API-Key')
    if not api_key:
        return False
    return APIKey.objects.filter(key=api_key, is_active=True).exists()

@api_view(['POST'])
def receive_process_data(request):
    if not authenticate_api_key(request):
        return Response({'error': 'Invalid or missing API key'}, 
                       status=status.HTTP_401_UNAUTHORIZED)
    
    serializer = ProcessDataSerializer(data=request.data)
    if serializer.is_valid():
        # Create snapshot
        snapshot = ProcessSnapshot.objects.create(
            hostname=serializer.validated_data['hostname']
        )
        
        # Create processes
        for process_data in serializer.validated_data['processes']:
            Process.objects.create(snapshot=snapshot, **process_data)
        
        return Response({'success': True, 'snapshot_id': snapshot.id}, 
                       status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_latest_processes(request):
    hostname = request.GET.get('hostname')
    
    query = ProcessSnapshot.objects.all()
    if hostname:
        query = query.filter(hostname=hostname)
    
    latest_snapshot = query.first()
    if not latest_snapshot:
        return Response({'error': 'No data found'}, 
                       status=status.HTTP_404_NOT_FOUND)
    
    serializer = ProcessSnapshotSerializer(latest_snapshot)
    return Response(serializer.data)

@api_view(['GET'])
def get_hostnames(request):
    hostnames = ProcessSnapshot.objects.values_list('hostname', flat=True).distinct()
    return Response({'hostnames': list(hostnames)})

def index(request):
    return render(request, 'monitor/index.html')
