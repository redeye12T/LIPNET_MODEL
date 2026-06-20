import tensorflow as tf
from utils.preprocess import load_video,padd_frames,face_detector
from utils.decoder import num_to_char
from utils.logger import logger
model=tf.keras.models.load_model("model/best_model.keras",
                                    compile=False)
logger.info("model loaded sucsufully ")
def predict_video(video_path):
    try:
        frames=load_video(video_path,face_detector)
        frames=padd_frames(frames)
        logger.info("Loading model..")

        prediction=model.predict(frames)
        decoded, _ = tf.keras.backend.ctc_decode(
                      prediction,
                      input_length=[prediction.shape[1]],
                      greedy=True
                    )
        decoded = decoded[0].numpy()
        text = tf.strings.reduce_join(
        num_to_char(decoded[0])
        ).numpy().decode("utf-8")
        return {'data':text}
        
    except Exception as e:
        logger.error(f'error in model creation {e}',
                     exc_info=True)
        raise