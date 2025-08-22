from rest_framework import serializers
from .models import ProcessSnapshot, Process

class ProcessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Process
        fields = ['pid', 'ppid', 'name', 'cpu_percent', 'memory_percent', 
                 'memory_info', 'status', 'create_time']

class ProcessSnapshotSerializer(serializers.ModelSerializer):
    processes = ProcessSerializer(many=True, read_only=True)
    
    class Meta:
        model = ProcessSnapshot
        fields = ['id', 'hostname', 'timestamp', 'processes']

class ProcessDataSerializer(serializers.Serializer):
    hostname = serializers.CharField(max_length=255)
    processes = ProcessSerializer(many=True)
