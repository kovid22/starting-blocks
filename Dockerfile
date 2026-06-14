# 1. Get the base operating system and Python version
FROM python:3.11-slim

# 2. Create a working folder inside the container
WORKDIR /app

# 3. Copy your script from your Windows laptop into the container's /app folder
COPY drill_3.py .

# 4. Tell the container what command to run when it wakes up
CMD ["python", "drill_3.py"]