import cv2
from utils.logger import logger
import tensorflow as tf

logger.info("Creating face detector...")

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if face_detector.empty():
    logger.error(
        "Failed to load haarcascade_frontalface_default.xml"
    )
    raise RuntimeError(
        "Face detector could not be loaded"
    )

logger.info("Face detector loaded successfully")

def load_video(video_path,face_detector=face_detector):
  try:
    if not video_path:
        logger.error('video path not exists')
        raise ValueError("Video path not exists")
    cap=cv2.VideoCapture(video_path)
    if not cap.isOpened():
        logger.error(f"Cannot open video: {video_path}")
        raise ValueError("Video could not be opened")
    logger.info("video is loading sucessfully")
    frames=[]
    while True:
        ret,frame=cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()
    
    processed_frames=[]
    for frame in frames:
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )
        if len(faces)==0:
         continue
        x,y,w,h=faces[0]
        face=frame[y:y+h,x:x+w]
        mouth=face[int(h*0.68):h, int(w*0.05):int(w*1)]
        mouth=cv2.cvtColor(mouth,cv2.COLOR_BGR2GRAY)
        mouth=cv2.resize(mouth,(140,46))
        processed_frames.append(mouth)
    if len(processed_frames) == 0:
        logger.error("No faces detected in any frame")
        raise ValueError("No faces detected in video")
    frames=tf.stack(processed_frames)
    frames=tf.cast(frames,tf.float32)
    mean = tf.math.reduce_mean(frames)
    std = tf.math.reduce_std(frames)
    frames = (frames - mean) / (std + 1e-6)
    logger.info('frames created sucesssfully')
    return frames
  except Exception as e:
     logger.error(f"Error in video processing: {e}",
                  exc_info=True)
     raise
def padd_frames(frames):
  try:
    logger.info('padding is created')
    num_frames = tf.shape(frames)[0]

    if num_frames < 75:

        pad_frames = tf.zeros(
            [75 - num_frames, 46, 140],
            dtype=tf.float32
        )

        frames = tf.concat(
            [frames, pad_frames],
            axis=0
        )

    else:
        frames = frames[:75]
    frames=tf.expand_dims(frames,axis=-1)
    logger.info(f'padding completed ,shape is {frames.shape}')
    return tf.expand_dims(frames,axis=0)
  except Exception as e:
     logger.error(f'there is error in padding file {e}',
                  exc_info=True)
     raise
  

