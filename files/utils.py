# files/utils.py
from django.conf import settings
from storages.backends.sftpstorage import SFTPStorage

def get_user_sftp_storage(user):
    return SFTPStorage(
        host=settings.SFTP_STORAGE_HOST,
        username=settings.SFTP_STORAGE_PARAMS["username"],
        password=settings.SFTP_STORAGE_PARAMS["password"],
        port=settings.SFTP_STORAGE_PARAMS.get("port", 22),
        location=f"upload/{user.username}"
    )
