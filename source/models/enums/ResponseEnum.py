from enum import Enum
class ResponseSignals(Enum):
    FILE_TYPE_NOT_SUPPORTED = "File type not supported"
    FILE_TOO_LARGE = "File too large"
    FILE_UPLOAD_SUCCESS = "File uploaded successfully"
    FILE_UPLOAD_FAILURE = "File upload failed"
