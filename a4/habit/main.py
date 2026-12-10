import requests
from datetime import datetime

pixela_endpoint = "https://pixe.la/v1/users"

token = "abcdefghijkl"
username = "testuserm"

graph_endpoint = f"{pixela_endpoint}/{username}/graphs"

graph_config = {
    "id": "graph1",
    "name": "productive",
    "unit": "hours",
    "type": "int",
    "color": "sora",
}

graph_id = "graph1"

headers = {
    "X-USER-TOKEN": token,
}

pixel_creation_endpoint = f"{graph_endpoint}/{graph_id}"

today = datetime.now()

pixel_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": "3",
}

response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
print(response.text)

update_endpoint = f"{pixel_creation_endpoint}/yyyymmdd"
# response = requests.put(url=update_endpoint, json=pixel_data, headers=headers)

#response = requests.delete(url=update_endpoint, headers=headers)
