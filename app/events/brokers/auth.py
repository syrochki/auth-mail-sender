from faststream.nats import NatsRouter

from app.events.handlers import auth


router = NatsRouter()


router.subscriber("user.register")(auth.after_user_registration)
router.subscriber("user.login")(auth.after_user_login)
