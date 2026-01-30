FROM python:3-alpine

ADD ../../../homework/app/requirements.txt /tmp/requirements.txt

RUN pip install -r /tmp/requirements.txt

ADD flask_app.py /var/server/app.py

CMD python /var/server/app.py