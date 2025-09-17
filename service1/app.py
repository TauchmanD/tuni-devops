from fastapi import FastAPI, Response
import time
import os
import shutil
import logging
import requests
import datetime


NAME = 'Service 1'
VStorage_file_path = os.environ.get("VSTORAGE_PATH", "../vstorage")
storage_url = os.environ.get("STORAGE_URL", 'http://127.0.0.1:5000/log')
service2_url = os.environ.get("SERVICE2_URL", "http://127.0.0.1:3000/status")

app = FastAPI()
start_time = time.time()
logger = logging.getLogger()

@app.get("/log")
def log():
    result = requests.get(storage_url)
    return Response(result.text, media_type='text/plain')


@app.get("/status")
def status():
    logger.info(f"{NAME} analyses its status and creates the record")
    uptime_seconds = int(time.time() - start_time)
    hours, _ = divmod(uptime_seconds, 3600)
    _, _, free_storage = shutil.disk_usage("/")
    free_storage = free_storage // (1024 * 1024)

    timestamp = datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"
    
    record1 = f"{timestamp}: uptime {hours} hours, free disk in root: {free_storage} MBytes"

    requests.post(storage_url, data=record1)

    logger.info(f'{NAME} writes the record at the end of vStorage')
    with open(VStorage_file_path, "a") as f:
        f.write(record1 + "\n")

    
    record2 = requests.get(service2_url).text

    return Response(record1 + "\n" + record2, media_type='text/plain')