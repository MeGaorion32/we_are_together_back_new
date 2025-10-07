import json
from channels.generic.websocket import AsyncWebsocketConsumer, WebsocketConsumer
from channels.db import database_sync_to_async
from .models import Room, Message
from .serializers import MessageSerializer
from asgiref.sync import sync_to_async
from user.models import UserModel
from channels.auth import login


class ChatConsumer(AsyncWebsocketConsumer):
    def get_user(self, id):
        return UserModel.objects.get(id=id)

    def get_room(self, name):
        return Room.objects.get(name=name)

    def post_room(self, name):
        return Room.objects.create(name=name)

    def get_messages(self):
        messages = Message.objects.filter(
            room=self.room_model.id).order_by('sended_at')
        serializer = MessageSerializer(messages, many=True)
        return serializer.data

    def post_message(self, message):
        return Message.objects.create(**message)

    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = 'chat_%s' % self.room_name
        # self.user_name =  database_sync_to_async(self.get_name)

        try:
            self.room_model = await database_sync_to_async(self.get_room)(self.room_name)
        except Room.DoesNotExist:
            self.room_model = await database_sync_to_async(self.post_room)(self.room_name)
        messages = await database_sync_to_async(self.get_messages)()

        self.user = self.scope["user"]

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

        await self.channel_layer.send(self.channel_name, {
            'type': 'chat_init',
            'text': messages
        })

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from WebSocket
    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['message']
        user = text_data_json['user']

        # login the user to this session.
        # await login(self.scope, user)
        # save the session (if the session backend does not access the db you can use `sync_to_async`)
        # await database_sync_to_async(self.scope["session"].save)()

        # await logout(self_scope)
        user_model = await database_sync_to_async(self.get_user)(user['id'])
        await database_sync_to_async(self.post_message)({'message': message, 'room': self.room_model, 'user': user_model})
        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'user': user
            }
        )

    async def chat_init(self, event):
        messages = event['text']
        for message in messages:
            await self.send(text_data=json.dumps({
                'message': message['message'],
                'user': message['user']
            }))

    # Receive message from room group
    async def chat_message(self, event):
        print(event)
        message = event['message']
        user = event['user']
        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'message': message,
            'user': user,

        }))


class SyncChatConsumer(WebsocketConsumer):

    def receive(self, text_data):
        ...
        async_to_sync(login)(self.scope, user)
        self.scope["session"].save()
