from .base import *
import cloudinary

DEBUG = False

# Hosts y Seguridad
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']
RENDER_EXTERNAL_HOSTNAME = config('RENDER_EXTERNAL_HOSTNAME', default=None)
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)
    CSRF_TRUSTED_ORIGINS = [f'https://{RENDER_EXTERNAL_HOSTNAME}', 'https://*.onrender.com']

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# 1. Base de Datos (MySQL - Render)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': config('DB_NAME').strip(),
        'USER': config('DB_USER').strip(),
        'PASSWORD': config('DB_PASSWORD').strip(),
        'HOST': config('DB_HOST').strip(),
        'PORT': config('DB_PORT', default='3306').strip(),
        'OPTIONS': {'connect_timeout': 10}
    }
}

# Requerido por cloudinary.uploader.destroy() en la lógica de videos
cloudinary.config(
    cloud_name=config('CLOUDINARY_CLOUD_NAME', default='').strip(),
    api_key=config('CLOUDINARY_API_KEY', default='').strip(),
    api_secret=config('CLOUDINARY_API_SECRET', default='').strip(),
    secure=True
)

# Requerido por django-cloudinary-storage para FileField / ImageField
CLOUDINARY_STORAGE = {
    'CLOUD_NAME': config('CLOUDINARY_CLOUD_NAME', default='').strip(),
    'API_KEY': config('CLOUDINARY_API_KEY', default='').strip(),
    'API_SECRET': config('CLOUDINARY_API_SECRET', default='').strip(),
}

STORAGES = {
    "default": {
        "BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# 3. Email (SendGrid HTTP API con fallback SMTP)
_sendgrid_key = config('SENDGRID_API_KEY', default='').strip()
if _sendgrid_key:
    EMAIL_BACKEND = 'core.sendgrid_backend.SendGridHTTPBackend'
    DEFAULT_FROM_EMAIL = config('EMAIL_FROM', default='soporte4310@gmail.com')
else:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_HOST = 'smtp.gmail.com'
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True
    EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='soporte4310@gmail.com')
    # Se agrega default='' para que no falle si se inicializa fuera del servidor de correos
    EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')
    DEFAULT_FROM_EMAIL = EMAIL_HOST_USER

SERVER_EMAIL = DEFAULT_FROM_EMAIL

# Destinatarios del reporte semanal
_email_recipients_env = config('EMAIL_RECIPIENTS', default='')
if _email_recipients_env:
    EMAIL_RECIPIENTS = [email.strip() for email in _email_recipients_env.split(',')]
else:
    EMAIL_RECIPIENTS = ['wtapia@inacap.cl', 'hleris@inacap.cl']

# 4. Logging de Producción
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'WARNING',
    },
}