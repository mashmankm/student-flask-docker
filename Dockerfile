# base image
FROM python:3.11-slim

# create working directory
WORKDIR /app

# copy files
COPY . .

# install libraries
RUN pip install --no-cache-dir -r requirements.txt

# expose port
EXPOSE 5000

# run app
CMD ["gunicorn","-b","0.0.0.0:5000","app2:app"]