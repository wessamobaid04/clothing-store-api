import os
from fastapi.templating import Jinja2Templates

template_dir = os.path.join(os.path.dirname(__file__), 'templates')  # Adjust based on actual path
templates = Jinja2Templates(directory=template_dir)
