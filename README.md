# DermaScan AI
AI-powered skin disease classification system built for Monarch Techfest 2026, where this project achieved **3rd place in the AI Category**

## Features
- Skin disease classification using deep learning
- Trained on image dataset
- Simple GUI for image upload and prediction

## Required Dependencies

Install dependencies using:

```bash
pip install -r requirements.txt
```

Libraries used:
TensorFlow,
NumPy,
Pillow (PIL),
Tkinter (Built-in with Python)

## How to Train the Model

Run:
```bash
python train.py
```
### OR
Simply run the train.py file using VSCODE or prefered IDE, or simply run the file through File Explorer

## Notes

Increase **EPOCHS** for better accuracy.
Default used: **15 EPOCHS**

## How to Run the App

After training is done, Run:

```bash
python app.py
```
### OR
Simply run the app.py file using VSCODE or prefered IDE, or simply run the file through File Explorer

## Dataset Setup
The dataset is **NOT** included in this repository.

To use your own dataset:
```text
dataset/
 ├── eczema/
 ├── melanoma/
 ├── normal/
 ├── warts/
```
make the above folders and make sure the names of the folders are the names of the diseases
### Important Notes
Dataset images are sourced from online datasets and are not owned by me.
Images are excluded from this repository intentionally
Ensure folder names match **class_names** in **app.py** (case sensitive)

EG: in app.py update **Line 9**:
```python
class_names = ["eczema","melanoma","normal","warts"]
```
This must match your dataset folder names exactly

## AUTHOR
Solo-developed AI project for **educational** and **competition** use only