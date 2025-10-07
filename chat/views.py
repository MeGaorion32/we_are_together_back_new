from rest_framework.views import APIView
from rest_framework.status import HTTP_200_OK
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import render
from chat.models import Room
from chat.serializers import RoomSerializer
def index(request):
    rooms = Room.objects.all()
    return render(request, 'chat/index.html', {'rooms':rooms})

def room(request, room_name):
    return render(request, 'chat/room.html', {
        'room_name': room_name
    })

class RoomsView(APIView):
    permission_classes=[AllowAny]
    def get(self, request):
        rooms = Room.objects.all()
        serializer = RoomSerializer(rooms, many=True)
        return Response(serializer.data, status=HTTP_200_OK)

    def post(self, request, data):
        
        room = get_object_or_404(Room)
        serializer = RoomSerializer(room, data=data)
        if serializer.is_valid():
            serializer.update(room, data)
        return Response({'msg': 'Room created', 'data': serializer.data}, status=status.HTTP_200_OK)