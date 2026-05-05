import uuid
import asyncio
import uvicorn
from pathlib import Path
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import shutil

current_dir = Path(__file__).resolve().parent
project_root = current_dir.parent

from agent.main_agent import run_deep_agent
from api.monitor import manager


app = FastAPI(title="DeepAgents API")


output_dir = project_root / "output"
output_dir.mkdir(exist_ok=True)


updated_dir = project_root / "updated"
updated_dir.mkdir(exist_ok=True)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TaskRequest(BaseModel):
    query:str
    thread_id:str =None

























