# LipNet - Lip Reading Model

A deep learning-based lip reading system that predicts spoken text from silent video clips by analyzing lip movements.

## Features

- Video preprocessing using OpenCV
- Face and mouth region extraction
- Deep learning model using TensorFlow/Keras
- CTC Loss for sequence prediction
- Converts lip movements into text
- FastAPI backend for inference
- Ready for Docker deployment

## Project Structure

```text
project/
│
├── backend/
│   ├── main.py
│   ├── utils/
│   └── models/
│
├── data/
│   ├── videos/
│   └── alignments/
│
├── notebooks/
│
├── best_model.keras
│
├── requirements.txt
│
├── Dockerfile
│
└── README.md
```

## Technologies Used

- Python
- TensorFlow
- OpenCV
- NumPy
- FastAPI
- Docker

## Model Architecture

The model consists of:

1. Conv3D Layers
2. MaxPooling3D Layers
3. TimeDistributed Flatten
4. Bidirectional LSTM Layers
5. Dense Output Layer
6. CTC Loss Function

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/lipnet-project.git
cd lipnet-project
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Start FastAPI server:

```bash
uvicorn backend.main:app --reload
```

Open browser:

```text
http://127.0.0.1:8000
```

## API Endpoint

### Predict Text from Video

```http
POST /predict
```

Upload a video file and receive the predicted text.

Example Response:

```json
{
  "prediction": "place blue at c two please"
}
```

## Training

Train the model using your training script:

```bash
python train.py
```

The best model is automatically saved as:

```text
best_model.keras
```

## Results

Sample Predictions:

| Actual | Prediction |
|----------|----------|
| place blue at c two please | place blue at c two please |
| set red at n nine soon | set red an n nine soon |
| place white at l zero now | place white at l zero now |

## Future Improvements

- Real-time webcam inference
- Better face tracking
- Transformer-based architecture
- Larger dataset
- Cloud deployment

## Author

Junaid Thaheer

## License

This project is for educational and research purposes.