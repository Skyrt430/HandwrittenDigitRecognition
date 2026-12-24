# Digit Recognizer

A Python project that recognizes handwritten digits using Machine Learning.

You can draw a number from 0 to 9 on the canvas, and the application will try to recognize which number you have drawn.

## Preview

The application has three main features:

- **Canvas:** Draw a digit using your mouse
- **Predict:** Ask the model to recognize your drawing
- **Clear:** Erase the canvas and start again

## Technologies Used

- **Python** - Used to build the application
- **Tkinter** - Used for the graphical interface
- **Pillow** - Used to process the drawings
- **Scikit-learn** - Used to train and run the model
- **Joblib** - Used to save and load the model
- **MNIST** - Dataset used to train the model

## Project Structure

```text
DigitRecognizer/
|
|-- app.py
|-- ia.py
|-- models/
    |-- modele_ia.joblib
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd DigitRecognizer
```

### 2. Create a virtual environment

```bash
# Windows
python -m venv venv

# Linux / macOS
python3 -m venv venv
```

### 3. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install the required packages

```bash
pip install -r requirements.txt
```

## Run the Application

Once everything is installed, run:

```bash
python app.py
```

The application will load the model if it already exists. If not, it will download the MNIST dataset and train the model before starting.

## How to Use

1. Open the application
2. Draw a number between 0 and 9 on the black canvas
3. Click **Predict** to see what the model recognizes
4. Click **Clear** if you want to try another number

## About the Model

The model is an `MLPClassifier` from Scikit-learn. It is trained using the MNIST dataset, which contains handwritten digits.

Before making a prediction, the drawing is resized to 28×28 pixels, which is the format expected by the model.

The trained model is saved in a `.joblib` file, so there is no need to train it again every time you launch the application.