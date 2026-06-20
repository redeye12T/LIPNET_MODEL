from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)

from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from predict import predict_video

import os
import traceback


app = FastAPI(
    title="LipNet API",
    description="Video to Text Prediction API",
    version="1.0.0"
)

# -------------------
# CORS
# -------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------
# Upload Folder
# -------------------

UPLOAD_DIR = "upload"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)

# -------------------
# Serve uploaded files
# -------------------

app.mount(
    "/upload",
    StaticFiles(directory=UPLOAD_DIR),
    name="upload"
)

# -------------------
# Home
# -------------------

@app.get("/")
async def home():

    return {
        "message": "LipNet API Running"
    }

# -------------------
# Predict
# -------------------

@app.post("/predict")
async def predict(
    file: UploadFile = File(...)
):

    if not file.filename:

        raise HTTPException(
            status_code=400,
            detail="No file uploaded"
        )

    if not file.content_type.startswith(
        "video"
    ):

        raise HTTPException(
            status_code=400,
            detail="Please upload a video file"
        )

    filepath = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    try:

        content = await file.read()

        with open(
            filepath,
            "wb"
        ) as f:

            f.write(content)

        print(
            f"\nVideo Saved: {filepath}"
        )

        result = await run_in_threadpool(
            predict_video,
            filepath
        )

        print(
            f"Prediction Returned: {result}"
        )

        return {
            "success": True,
            "filename": file.filename,
            "Prediction": str(result)
        }

    except Exception as e:

        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# -------------------
# List Videos
# -------------------

@app.get("/videos")
async def get_videos():

    videos = []

    for file in os.listdir(
        UPLOAD_DIR
    ):

        if file.lower().endswith(
            (
                ".mp4",
                ".avi",
                ".mov",
                ".mpg",
                ".mpeg",
                ".mkv"
            )
        ):

            videos.append(
                {
                    "name": file,
                    "url": f"/upload/{file}"
                }
            )

    return {
        "success": True,
        "count": len(videos),
        "videos": videos
    }

# -------------------
# Delete Video
# -------------------

@app.delete("/video/{filename}")
async def delete_video(
    filename: str
):

    filepath = os.path.join(
        UPLOAD_DIR,
        filename
    )

    if not os.path.exists(
        filepath
    ):

        raise HTTPException(
            status_code=404,
            detail="Video not found"
        )

    os.remove(filepath)

    return {
        "success": True,
        "message": f"{filename} deleted"
    }