import requests
from PIL import Image
import io

# Create a dummy image
img = Image.new('RGB', (100, 100), color = 'red')
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format='JPEG')
img_byte_arr = img_byte_arr.getvalue()

files = {'file': ('test.jpg', img_byte_arr, 'image/jpeg')}
data = {'tone': 'Default'}

print("Sending request...")
response = requests.post('http://127.0.0.1:8000/api/analyze', files=files, data=data)
print(response.status_code)
print(response.text)
