FROM python:3.11-slim

WORKDIR /app

# Install dependencies directly to avoid copying the huge root requirements.txt if not needed
# or just install the specific ones we know we need
RUN pip install pandas pymongo python-dotenv numpy

COPY etl_pipeline.py .
COPY ["PURCHASE ORDER DATA EXTRACT 2012-2015_0.csv", "./"]

CMD ["python", "etl_pipeline.py"]
