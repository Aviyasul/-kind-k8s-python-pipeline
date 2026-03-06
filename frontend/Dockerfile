FROM python:3.12

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install flask requests

COPY . .

EXPOSE 5002

CMD ["python", "app.py"]