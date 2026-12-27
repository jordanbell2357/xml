import shutil
import urllib.request

url = "https://s3-us-west-2.amazonaws.com/technical.greenbuttonalliance.org/library/sample-data/TestGBDataHourlyNineDaysBinnedDaily.xml"
output_path = "TestGBDataHourlyNineDaysBinnedDaily.xml"

# Optional: Add a User-Agent header if the server blocks default Python requests
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

with urllib.request.urlopen(req, timeout=30) as response, open(output_path, "wb") as out_file:
    shutil.copyfileobj(response, out_file)