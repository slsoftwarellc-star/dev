import os
import base64
import requests
import pandas as pd
from io import StringIO

api_key = "YOUR_OPENAI_API_KEY"

def process_image(image_path):
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')

    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
    
    payload = {
        "model": "gpt-4o",
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": "Extract this inventory table into CSV format. Use these headers: Index, Product Name, Flavor, Qty1, Qty2, Qty3, Qty4, Qty5, Qty6. Only return the CSV data."},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
            ]
        }]
    }
    
    response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
    return response.json()['choices'][0]['message']['content']

# Run for all images in folder
all_data = []
for filename in os.listdir("./photos"):
    if filename.endswith(".jpg"):
        csv_text = process_image(f"./photos/{filename}")
        all_data.append(csv_text.replace("```csv", "").replace("```", ""))

# Merge and save
final_df = pd.concat([pd.read_csv(StringIO(tx)) for tx in all_data])
final_df.to_csv("master_inventory.csv", index=False)