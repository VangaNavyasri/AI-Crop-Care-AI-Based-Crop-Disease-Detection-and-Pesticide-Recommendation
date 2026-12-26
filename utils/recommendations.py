
def get_recommendation(disease):

    disease_name = disease.split("___")[-1].lower()
    crop_name = disease.split("___")[0].replace("_", " ")

    # Healthy leaf
    if "healthy" in disease_name:
        return {
            "status": "Healthy Leaf 🌿",
            "cause": "No disease symptoms identified by the model.",
            "treatment": "No disease treatment is needed. Continue normal crop care.",
            "prevention": "Maintain proper watering, nutrition and regular leaf monitoring."
        }

    # Bacterial diseases
    if "bacterial" in disease_name:
        return {
            "status": "Bacterial Disease",
            "cause": "The model detected symptoms associated with a bacterial leaf disease.",
            "treatment": "Remove severely affected leaves, avoid working with wet plants and prevent water splashing between plants. Use only locally approved treatments when applicable.",
            "prevention": "Use healthy seeds or seedlings, maintain plant spacing and keep tools clean."
        }

    # Early blight
    if "early_blight" in disease_name:
        return {
            "status": "Early Blight",
            "cause": "A fungal disease commonly associated with Alternaria species.",
            "treatment": "Remove affected leaves, clear infected plant debris and avoid overhead irrigation. Apply a locally registered fungicide if needed, following its label.",
            "prevention": "Rotate crops, maintain proper spacing and avoid excessive leaf moisture."
        }

    # Late blight
    if "late_blight" in disease_name:
        return {
            "status": "Late Blight",
            "cause": "A disease commonly associated with Phytophthora infestans.",
            "treatment": "Remove infected plant material carefully, avoid overhead watering and use locally approved late-blight control measures according to the product label.",
            "prevention": "Monitor crops frequently, improve air circulation and avoid prolonged leaf wetness."
        }

    # Powdery mildew
    if "powdery_mildew" in disease_name:
        return {
            "status": "Powdery Mildew",
            "cause": "A fungal disease that produces powder-like growth on leaves.",
            "treatment": "Remove heavily affected leaves and improve air circulation. Use a locally approved powdery mildew treatment if necessary.",
            "prevention": "Maintain proper spacing and regularly inspect leaves."
        }

    # Rust
    if "rust" in disease_name:
        return {
            "status": "Rust Disease",
            "cause": "A fungal disease that can produce rust-coloured spots on leaves.",
            "treatment": "Remove severely infected leaves and manage crop debris. Use an approved rust-control fungicide if required.",
            "prevention": "Maintain good airflow and monitor the crop regularly."
        }

    # Leaf mold
    if "leaf_mold" in disease_name:
        return {
            "status": "Leaf Mold",
            "cause": "A fungal disease commonly associated with humid conditions.",
            "treatment": "Remove infected leaves and improve ventilation around the plants.",
            "prevention": "Avoid excessive humidity and overhead irrigation."
        }

    # Leaf spot
    if "leaf_spot" in disease_name or "scab" in disease_name:
        return {
            "status": "Leaf Spot Disease",
            "cause": "The model detected symptoms associated with leaf spotting.",
            "treatment": "Remove severely affected leaves and plant debris. Avoid splashing water onto leaves.",
            "prevention": "Maintain crop spacing, rotate crops and keep the field clean."
        }

    # Spider mites
    if "spider_mites" in disease_name:
        return {
            "status": "Spider Mite Infestation",
            "cause": "Possible damage caused by spider mites.",
            "treatment": "Inspect the underside of leaves, remove heavily infested leaves and use a locally approved mite-control product if necessary.",
            "prevention": "Monitor leaves regularly and protect beneficial insects."
        }

    # Virus diseases
    if "virus" in disease_name:
        return {
            "status": "Viral Disease",
            "cause": "The model detected symptoms associated with a plant virus.",
            "treatment": "Remove severely infected plants where appropriate, control insect vectors and remove nearby weed hosts. There is no general cure for an already virus-infected plant.",
            "prevention": "Use healthy planting material and manage aphids, whiteflies or other relevant insect vectors."
        }

    # Esca
    if "esca" in disease_name or "black_measles" in disease_name:
        return {
            "status": "Esca (Black Measles)",
            "cause": "A grapevine disease associated with fungal trunk pathogens.",
            "treatment": "Remove severely affected plant material and prune carefully during suitable dry conditions.",
            "prevention": "Use healthy planting material and protect pruning wounds."
        }

    # Greening
    if "greening" in disease_name or "huanglongbing" in disease_name:
        return {
            "status": "Citrus Greening",
            "cause": "A serious bacterial disease of citrus plants.",
            "treatment": "Monitor for psyllid insects, manage their population using locally approved methods and remove infected trees where recommended by local crop-health guidance.",
            "prevention": "Use certified disease-free planting material and regularly monitor citrus trees."
        }

    # Leaf scorch
    if "leaf_scorch" in disease_name:
        return {
            "status": "Leaf Scorch",
            "cause": "The model detected symptoms associated with leaf scorch.",
            "treatment": "Remove severely affected leaves and maintain consistent soil moisture without waterlogging.",
            "prevention": "Maintain proper irrigation and balanced crop nutrition."
        }

    # Target spot
    if "target_spot" in disease_name:
        return {
            "status": "Target Spot",
            "cause": "A leaf disease commonly associated with fungal infection.",
            "treatment": "Remove infected leaves, improve airflow and use an approved fungicide if necessary.",
            "prevention": "Avoid overhead irrigation and maintain proper plant spacing."
        }

    # Default recommendation
    return {
        "status": disease_name.replace("_", " ").title(),
        "cause": "The AI model identified this disease class.",
        "treatment": "Remove severely affected plant material, maintain field hygiene and follow suitable crop-specific disease management practices.",
        "prevention": "Monitor the crop regularly, maintain proper watering and use healthy planting material."
    }
