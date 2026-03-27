import torch
import cv2
import os
from groundingdino.util.inference import load_image, predict, load_model, annotate

# Force CPU
device = "cpu"

# Load model
config_file = r"C:\image _retrieval_platform\GroundingDINO\groundingdino\config\GroundingDINO_SwinT_OGC.py"
checkpoint_file = r"C:\image _retrieval_platform\GroundingDINO\groundingdino_swint_ogc.pth"

model = load_model(config_file, checkpoint_file)
model = model.to(device)


def detect_objects(image_path, prompt):
    # ✅ Load image
    image_source, image = load_image(image_path)

    # ✅ Predict
    boxes, logits, phrases = predict(
        model=model,
        image=image,
        caption=prompt,
        box_threshold=0.35,
        text_threshold=0.25,
        device=device
    )
    return boxes, phrases   

    # ✅ Debug
    print("Boxes:", boxes)
    print("Phrases:", phrases)

    # ✅ Draw bounding boxes
    annotated_frame = annotate(
        image_source=image_source,
        boxes=boxes,
        logits=logits,
        phrases=phrases
    )

    # ✅ Convert RGB → BGR
    annotated_frame = cv2.cvtColor(annotated_frame, cv2.COLOR_RGB2BGR)

    # ✅ Save output
    filename = os.path.basename(image_path)
    output_path = os.path.join("output", filename)

    cv2.imwrite(output_path, annotated_frame)

    return output_path, phrases