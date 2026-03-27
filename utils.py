# import cv2
# import os

# def draw_boxes(image_path, boxes, phrases):
#     image = cv2.imread(image_path)

#     for box, label in zip(boxes, phrases):
#         x1, y1, x2, y2 = map(int, box)

#         cv2.rectangle(image, (x1, y1), (x2, y2), (0,255,0), 2)
#         cv2.putText(image, label, (x1, y1-10),
#                     cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

#     os.makedirs("output", exist_ok=True)
#     output_path = f"output/result.jpg"
#     cv2.imwrite(output_path, image)

#     return output_path


import cv2
import os

def draw_boxes(image_path, boxes, phrases):
    image = cv2.imread(image_path)
    h, w, _ = image.shape

    for box, label in zip(boxes, phrases):
        # Convert tensor → list
        box = box.tolist()

        # Convert from center format → corner format
        cx, cy, bw, bh = box

        x1 = int((cx - bw / 2) * w)
        y1 = int((cy - bh / 2) * h)
        x2 = int((cx + bw / 2) * w)
        y2 = int((cy + bh / 2) * h)

        # Draw rectangle
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # Put label
        cv2.putText(image, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Save output
    filename = os.path.basename(image_path)
    output_path = os.path.join("output", filename)

    cv2.imwrite(output_path, image)

    return output_path