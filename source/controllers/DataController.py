import os
from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignals
from .ProjectController import ProjectController
import re
class DataController(BaseController) :
    def __init__(self):
        super().__init__()
        self.project_controller = ProjectController()

    def validate_data(self, file: UploadFile)-> bool:
        if file.content_type not in self.settings.FILE_ALLOWED_TYPES :
            return False,ResponseSignals.FILE_TYPE_NOT_SUPPORTED
        if file.size > self.settings.FILE_MAX_SIZE_MB * 1024 * 1024:
            return False,ResponseSignals.FILE_TOO_LARGE
        return True,ResponseSignals.FILE_UPLOAD_SUCCESS
    
    def  generate_unique_filename(self, filename: str, project_id: str) -> str:
        random_key = self.generate_random_string()
        project_path = self.project_controller.get_project_path(project_id)
        clean_filename = self.get_clean_filename(filename)
        new_filepath = os.path.join(project_path, random_key + '_' + clean_filename)

        while os.path.exists(new_filepath):
            random_key = self.generate_random_string()
            new_filepath = os.path.join(project_path, random_key + '_' + clean_filename)
            
        return new_filepath
        


    def get_clean_filename(self, filename: str) -> str:
        # Remove any spatial characters expect underscores, and dots
        clean_filename = re.sub(r'[^\w.]','', filename.strip())
        clean_filename = clean_filename.replace(' ', '_')   
        return clean_filename
        
       
        
       
  