import cv2
import numpy as np


def fill_area_with_text(
    image,
    text,
    position,
    width,
    height,
    font=cv2.FONT_HERSHEY_SIMPLEX,
    font_scale=0.3,
    font_thickness=1,
):
    text_size = cv2.getTextSize(text, font, font_scale, font_thickness)[0]
    text_x, text_y = text_size

    for y in range(position[1], position[1] + height, text_y + 2):
        for x in range(position[0], position[0] + width, text_x + 2):
            cv2.putText(
                image,
                text,
                (x, y),
                font,
                font_scale,
                (0, 0, 0),
                font_thickness,
            )


# def replace_colored_areas_with_symbols(
#     image_path, color_symbol_map, output_path
# ):
#     # Load the image
#     image = cv2.imread(image_path)
#     if image is None:
#         raise ValueError("Image not found or unable to read the image.")

#     # Convert the image to HSV for better color segmentation
#     hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

#     # Iterate over each color-symbol pair
#     for color, symbol in color_symbol_map.items():
#         # Convert color ranges to tuples if needed
#         if not isinstance(color[0], tuple):
#             color = (tuple(color[0]), tuple(color[1]))

#         lower_color = np.array(color[0])
#         upper_color = np.array(color[1])

#         # Create a mask for the color
#         mask = cv2.inRange(hsv_image, lower_color, upper_color)

#         # Find contours for the current color mask
#         contours, _ = cv2.findContours(
#             mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
#         )

#         # Iterate over contours and fill the area with the symbol
#         for contour in contours:
#             x, y, w, h = cv2.boundingRect(contour)
#             fill_area_with_text(image, symbol, (x, y), w, h)

#     # Save the output image
#     cv2.imwrite(output_path, image)


# Define the color ranges and corresponding symbols
color_symbol_map = {
    # Colors are defined in HSV (Hue, Saturation, Value)
    # Green color range and symbol ".."
    ((35, 100, 100), (85, 255, 255)): "..",
    # Red color range and symbol "++"
    ((0, 100, 100), (10, 255, 255)): "++",
    ((160, 100, 100), (180, 255, 255)): "++",
    # Blue color range and symbol "**"
    ((100, 100, 100), (140, 255, 255)): "**",
}

# # Example usage
# input_image_path = "cbimage2.jpg"
# output_image_path = "output_image.png"

# replace_colored_areas_with_symbols(
#     input_image_path, color_symbol_map, output_image_path
# )


import json
import requests


def generate_completion(prompt, model_path="/home/ubuntu/hackathon_model_2/"):
    def convert_to_special_format(json_data):
        output = "<|begin_of_text|>"
        for entry in json_data:
            if entry["role"] == "system":
                output += f'<|start_header_id|>system<|end_header_id|>\n\n{entry["content"]}<|eot_id|>'
            elif entry["role"] == "user":
                output += f'\n<|start_header_id|>{entry["role"]}<|end_header_id|>\n\n{entry["content"]}<|eot_id|>'
                if json_data.index(entry) != len(json_data) - 1:
                    output += ""
            elif entry["role"] == "assistant":
                output += f'\n<|start_header_id|>{entry["role"]}<|end_header_id|>\n\n{entry["content"]}<|eot_id|>'

        output += "\n<|start_header_id|>assistant<|end_header_id|>"
        return output

    json_data = [
        {
            "role": "system",
            "content": "Extract the most important 5 keywords from the following text.",
        },
        {
            "role": "user",
            "content": "Dali, Güney Kafkas halklarının mitolojisindeki bir tanrıçadır. Özellikle Svan efsanelerinde görülmekle beraber, Megreller gibi diğer Güney Kafkas halklarında da Dali'ye eş değer kabul edilen figürler bulunmaktadır. Dali, dağ keçisi ve geyik gibi vahşi dağ hayvanlarının koruyuculuğunu yapan bir av tanrıçasıdır. Dali'nin yasaklarına itaat eden avcılar avlarında başarıya ulaşırken; kurallarına uymayanlar cezalandırılır. Dali, efsanelerde çoğunlukla altın saça ve parlayan cilde sahip güzel ve çıplak bir kadın olarak tasvir edilir.",
        },
        {
            "role": "assistant",
            "content": "1.Tanrıça\n 2.Güney Kafkasya\n 3.Mitoloji\n 4.Koruyucu\n 5.Av tanrıçası",
        },
        {"role": "user", "content": prompt},
    ]

    special_format_output = convert_to_special_format(json_data)

    payload = json.dumps(
        {
            "model": model_path,
            "prompt": special_format_output,
            "temperature": 0.01,
            "top_p": 0.95,
            "max_tokens": 1024,
            "repetition_penalty": 1.1,
            "stop_token_ids": [128001, 128009],
            "skip_special_tokens": True,
        }
    )

    headers = {
        "Content-Type": "application/json",
    }

    url = "https://inference2.t3ai.org/v1/completions"
    response = requests.post(url, headers=headers, data=payload)

    if response.status_code == 200:
        pretty_response = json.loads(response.text)
        return pretty_response["choices"][0]["text"]
    else:
        return f"Error: {response.status_code}, {response.text}"
