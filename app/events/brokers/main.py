from faststream.nats import NatsBroker
from faststream import FastStream

from app.core.config import settings
from app.events.brokers import auth


broker = NatsBroker(settings.NATS_URL)
stream = FastStream(broker)


broker.include_router(auth.router, prefix="auth_")
