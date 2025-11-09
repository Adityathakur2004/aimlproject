# Dataset Schema for Crop Disease Prediction System

This document outlines the data structure and schema for the comprehensive crop disease prediction and treatment system covering Indian agriculture.

## Overview

The dataset is designed to support:
- Image-based disease detection
- Localized treatment recommendations
- Regional adaptation across India's agro-climatic zones
- Multilingual support for farmers

## Core Entities

### 1. Crops
```json
{
  "crop_id": "string (UUID)",
  "name": {
    "en": "Rice",
    "hi": "चावल",
    "regional": "Vari"
  },
  "category": "cereals|pulses|oilseeds|vegetables|fruits|spices|commercial",
  "scientific_name": "Oryza sativa",
  "growing_regions": ["array of region_ids"],
  "season": "kharif|rabi|zaid|perennial",
  "growth_stages": ["seedling", "vegetative", "flowering", "fruiting", "maturity"]
}
```

### 2. Diseases
```json
{
  "disease_id": "string (UUID)",
  "name": {
    "en": "Bacterial Blight",
    "hi": "बैक्टीरियल ब्लाइट",
    "regional": "Local name"
  },
  "scientific_name": "Xanthomonas oryzae",
  "affected_crops": ["array of crop_ids"],
  "symptoms": {
    "leaves": ["water-soaked lesions", "yellow halos"],
    "stems": ["dark streaks"],
    "fruits": ["spots", "rot"]
  },
  "causative_agent": "bacteria|fungi|virus|nematode|pest",
  "severity_levels": ["mild", "moderate", "severe"],
  "regional_prevalence": {
    "zone_id": "prevalence_score (0-1)"
  }
}
```

### 3. Regions/Agro-Climatic Zones
```json
{
  "region_id": "string (UUID)",
  "name": "Western Himalayan Region",
  "states": ["Jammu & Kashmir", "Himachal Pradesh", "Uttarakhand"],
  "climate": {
    "temperature_range": {"min": 5, "max": 25},
    "rainfall_range": {"min": 1000, "max": 2500},
    "humidity_range": {"min": 60, "max": 90}
  },
  "soil_types": ["alluvial", "sandy loam", "clay loam"],
  "common_crops": ["array of crop_ids"],
  "disease_patterns": {
    "seasonal": {
      "monsoon": ["blast", "blight"],
      "winter": ["rust", "powdery mildew"]
    }
  }
}
```

### 4. Treatments
```json
{
  "treatment_id": "string (UUID)",
  "disease_id": "string",
  "region_id": "string",
  "crop_stage": "string",
  "severity_level": "string",
  "methods": {
    "organic": [
      {
        "name": "Neem oil spray",
        "application": "Foliar spray every 7 days",
        "dosage": "5ml per liter water",
        "precautions": ["Avoid during flowering"]
      }
    ],
    "chemical": [
      {
        "name": "Copper oxychloride",
        "active_ingredient": "50% WP",
        "dosage": "3g per liter water",
        "safety_period": "15 days",
        "regulatory_info": "Approved by CIB&RC"
      }
    ],
    "ipm": [
      {
        "cultural": ["Crop rotation", "Field sanitation"],
        "biological": ["Trichoderma application"],
        "mechanical": ["Removal of infected parts"]
      }
    ]
  },
  "effectiveness_score": 0.85,
  "cost_estimate": {
    "low": 50,
    "medium": 150,
    "high": 300
  }
}
```

### 5. Image Dataset
```json
{
  "image_id": "string (UUID)",
  "filename": "rice_blight_001.jpg",
  "crop_id": "string",
  "disease_id": "string",
  "region_id": "string",
  "plant_part": "leaf|stem|fruit|root|whole_plant",
  "severity_level": "mild|moderate|severe",
  "metadata": {
    "camera_type": "smartphone|dslr",
    "lighting": "natural|artificial",
    "angle": "top|side|bottom",
    "resolution": "width x height",
    "timestamp": "ISO 8601 datetime",
    "location": {
      "latitude": 28.6139,
      "longitude": 77.2090,
      "accuracy": 10
    }
  },
  "annotations": {
    "bounding_boxes": [
      {
        "x": 100,
        "y": 150,
        "width": 200,
        "height": 180,
        "label": "lesion"
      }
    ],
    "segmentation_masks": "base64 encoded mask",
    "keypoints": [
      {"x": 150, "y": 200, "label": "lesion_center"}
    ]
  },
  "quality_score": 0.9,
  "verified_by": "expert_id"
}
```

### 6. Farmers/User Profiles
```json
{
  "user_id": "string (UUID)",
  "name": "Farmer Name",
  "phone": "+91-9876543210",
  "language_preference": "hi|en|ta|bn|... (ISO 639-1)",
  "location": {
    "village": "Village Name",
    "district": "District Name",
    "state": "State Name",
    "region_id": "string"
  },
  "farm_details": {
    "size": 2.5, // in acres
    "soil_type": "alluvial",
    "irrigation_type": "canal|borewell|rainfed",
    "crops_grown": ["array of crop_ids"],
    "farming_type": "organic|conventional|mixed"
  },
  "usage_history": {
    "queries_count": 150,
    "successful_diagnoses": 120,
    "feedback_score": 4.2
  }
}
```

## Database Schema (Relational)

### Tables
- `crops` - Crop information
- `diseases` - Disease catalog
- `regions` - Agro-climatic zones
- `treatments` - Treatment protocols
- `images` - Training/validation images
- `crop_disease` - Many-to-many relationship
- `region_disease` - Regional disease prevalence
- `users` - Farmer profiles
- `diagnoses` - User diagnosis history
- `feedback` - User feedback on predictions

### Key Relationships
- Crops ↔ Diseases (many-to-many)
- Diseases ↔ Treatments (one-to-many, filtered by region)
- Regions ↔ Diseases (prevalence mapping)
- Images → Crops, Diseases, Regions
- Users → Regions
- Diagnoses → Users, Images, Diseases

## Data Collection Strategy

### Sources
1. **Agricultural Universities**: ICAR institutes, state ag universities
2. **Government Departments**: Ministry of Agriculture, state departments
3. **Research Organizations**: ICRISAT, IARI, etc.
4. **Farmer Cooperatives**: Crowdsourced data with validation
5. **Private Sector**: Agri-tech companies, seed companies

### Annotation Pipeline
1. **Raw Collection**: Images from farmers and experts
2. **Initial Labeling**: Automated + manual classification
3. **Expert Validation**: Agricultural scientists review
4. **Quality Control**: Multiple reviewers, consensus scoring
5. **Metadata Enrichment**: Location, weather, soil data integration

## Data Quality Standards

### Image Quality
- Minimum resolution: 1024x768
- Clear focus on affected areas
- Consistent lighting and angles
- Representative of real-world conditions

### Annotation Standards
- Inter-annotator agreement > 0.85
- Expert validation for all disease classifications
- Consistent symptom descriptions
- Regional context verification

### Update Frequency
- Monthly model retraining with new data
- Quarterly disease pattern updates
- Annual regional prevalence recalibration

## Privacy and Ethics

### Data Privacy
- Farmer location data anonymized
- Images stored with consent
- User data encrypted and secure
- Compliance with Indian data protection laws

### Ethical Considerations
- No exploitation of farmer data
- Transparent AI decision-making
- Cultural sensitivity in recommendations
- Accessibility for all farmer categories

## Implementation Notes

### Storage
- Images: Cloud storage (AWS S3/GCP Cloud Storage)
- Metadata: PostgreSQL with JSONB for flexible schemas
- Vector embeddings: Specialized vector databases (Pinecone/Weaviate)

### APIs
- RESTful APIs for data access
- GraphQL for complex queries
- Real-time WebSocket for live updates

### Versioning
- Dataset versions with semantic versioning
- Model versions tied to dataset versions
- API versioning for backward compatibility
