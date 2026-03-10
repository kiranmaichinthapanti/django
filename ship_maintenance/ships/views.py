from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Ship, Maintenance
from .forms import ShipForm
from .serializers import MaintenanceSerializer, ShipSerializer
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
def create_ship(request):
    if request.method == 'POST':
        form = ShipForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ship_list')
        else:
            return HttpResponse("Invalid data", status=400)
    else:
        form = ShipForm()
        return render(request, 'register_ship.html', {'form':form})
@api_view(['GET'])
def ship_list(request):
    # ships = Ship.objects.all()
    # return render(request, 'ship_list.html', {'ships':ships})
    ship = Ship.objects.all()
    serializer = ShipSerializer(ship, many=True)
    return Response(serializer.data , status=status.HTTP_200_OK)

def update_ship(request, id):
    ship = Ship.objects.get(id=id)
    form = ShipForm(instance=ship)

    if request.method == "POST":
        form = ShipForm(request.POST, instance=ship)
        if form.is_valid():
            form.save()
            return redirect('ship_list')

    return render(request, 'update_ship.html', {'form': form})

def delete_ship(request, id):
    ship = Ship.objects.get(id=id)
    if request.method == "POST":
        ship.delete()
        return redirect('ship_list')
    else:
        return render(request, 'delete_ship.html', {'ship': ship})
    
@api_view(['POST'])
def create_maintenance(request):
    serializer = MaintenanceSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
def all_maintenance(request):
    maintenance = Maintenance.objects.all()
    serializer = MaintenanceSerializer(maintenance, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
def get_maintenance(request, id):
    try:
        maintenance = Maintenance.objects.get(pk=id)
        serializer = MaintenanceSerializer(maintenance)
        return Response(serializer.data)
    except Maintenance.DoesNotExist:
        return Response({'error': 'Maintenance not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
def update_maintenance(request, id):
    try:
        maintenance = Maintenance.objects.get(pk=id)
        serializer = MaintenanceSerializer(maintenance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Maintenance.DoesNotExist:
        return Response({'error' : 'Maintenance not found' }, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_maintenance(request, id):
    try:
        maintenance = Maintenance.objects.get(pk=id)
        maintenance.delete()
        return Response({'message': 'Item deleted successfully'})
    except Maintenance.DoesNotExist:
        return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)