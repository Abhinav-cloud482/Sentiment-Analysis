# Sentiment-Analysis

# Enhanced Sentiment Analyzer

A sleek and interactive desktop application built with Python and Tkinter that analyzes the sentiment of user-input text using **TextBlob**. Whether you're feeling 😊, 😠, or 😐 — this tool detects it with flair and provides a polarity score to quantify emotional tone.

## Features

- **Sentiment Analysis** using TextBlob (Positive, Negative, Neutral)
- **Emoji-enhanced feedback** for intuitive emotional cues
- **Live character count** as you type
- **Progress bar** visualizing sentiment polarity
- **Clipboard copy** for quick sharing
- **Save to file** functionality
- **Light/Dark theme toggle** for personalized aesthetics
- **Tooltips** for better usability

## GUI Preview

Launches a modern Tkinter-based interface with intuitive controls and responsive design. 

## Installation

Make sure you have Python 3 installed. Then install the required packages :

```bash

pip install textblob pyperclip

```

Note : tkinter comes pre-installed with most Python distributions.

## How to Run
Simply execute the Python script :

```bash

python sentiment_analyzer.py

```

## Dependencies
| Package | Purpose | 

| textblob | Sentiment analysis | 

| tkinter | GUI framework | 

| pyperclip | Clipboard operations | 



## Sentiment Logic
- Polarity > 0 → Positive 😊
- Polarity < 0 → Negative 😠
- Polarity = 0 → Neutral 😐
  
## File Structure

```bash

sentiment_analyzer.py
README.md

```

## Behind the Scenes
The app uses TextBlob to compute sentiment polarity and maps it to an emoji-enhanced label. The GUI is built with tkinter, featuring custom themes, tooltips, and interactive widgets.

## Example Input

```bash

I love how the weather is today!

```

Output :

```bash

😊 Sentiment : Positive
Polarity Score: 0.50

```

## Reset & Save
- Clear : Resets input and output
- Copy : Copies result to clipboard
- Save : Saves result to .txt file

## Theme Toggle
Switch between light and dark modes with a single click for a more comfortable viewing experience.

## License
This project is open-source and free to use under the MIT License.

Made with ❤️ and Python.






