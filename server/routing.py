from channels.routing import ProtocolTypeRouter, URLRouter
from my_proj.chat.routing import websockets

application = ProtocolTypeRouter({
    "websocket": websockets,
})