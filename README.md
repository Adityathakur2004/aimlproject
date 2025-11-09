# Universal Crop Disease Prediction & Treatment System (India)

A comprehensive AI-powered system for predicting crop diseases and recommending effective treatments across all major crops grown in India.

## Overview

This system leverages machine learning and computer vision to help farmers identify crop diseases early and receive localized treatment recommendations. It covers diverse crops including cereals, pulses, oilseeds, vegetables, fruits, spices, and commercial crops, while accounting for India's regional variations in climate, soil, and farming practices.

## Features

- **Disease Prediction**: AI model trained on crop images (leaves, stems, fruits) to detect diseases
- **Treatment Recommendations**: Localized suggestions using organic, chemical, and integrated pest management methods
- **Multilingual Support**: Interface available in major Indian languages
- **Regional Adaptation**: Considers agro-climatic zones across India
- **Real-time Adaptability**: Integrates with weather and soil data for dynamic recommendations
- **Farmer-Friendly UI**: Simple interface for uploading images and receiving guidance

## Project Structure

```
cropdisease/
├── README.md
├── TODO.md
├── docs/
│   ├── project_proposal.md
│   ├── dataset_schema.md
│   └── ui_design.md
├── src/
│   ├── app.py
│   ├── models/
│   └── utils/
├── data/
│   ├── raw/
│   ├── processed/
│   └── models/
└── models/
    ├── disease_classifier.h5
    └── treatment_recommender.pkl
```

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python src/app.py`

## Contributing

Contributions are welcome! Please see the project proposal in `docs/` for detailed roadmap and guidelines.
