import os
from fastapi import APIRouter, UploadFile,status,Depends
from helpers.config import get_settings, Settings
from fastapi.responses import JSONResponse
from controllers import DataController
from controllers import ProjectController
import aiofiles
from models import ResponseSignals


data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","data"]
)


@data_router.post("/upload/{project_id}")
async def upload_data(
    project_id: str,
    file: UploadFile,
    settings: Settings = Depends(get_settings)
):
    is_valid, message = DataController().validate_data(file)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "message": message.value
            }
        )

    project_path_dir = ProjectController().get_project_path(project_id)
    file_path = os.path.join(project_path_dir, file.filename)

    async with aiofiles.open(file_path, 'wb') as f:
        while content := await file.read(settings.FILE_DEFAULT_CHUNCK_SIZE):
            await f.write(content)

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "message": ResponseSignals.FILE_UPLOAD_SUCCESS.value,
            "file_path": file_path
        }
    )

