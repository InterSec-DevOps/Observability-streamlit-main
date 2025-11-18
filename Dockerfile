FROM python:3.9
LABEL Author="Aizaz Makandar" MailId="mohd.makandar@walmart.com" Team_DL="gteoelx@email.wal-mart.com"
ENV http_proxy http://sysproxy.wal-mart.com:8080
ENV https_proxy http://sysproxy.wal-mart.com:8080
WORKDIR /app
COPY --chown=app . /app
COPY --chown=app ./requirements.txt /app/requirements.txt
#RUN pip install -i https://pypi.ci.artifacts.walmart.com/artifactory/api/pypi/pythonhosted-pypi-release-remote/simple --no-cache-dir  -r requirements.txt
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
EXPOSE 8501
ENTRYPOINT ["streamlit", "run"]
CMD ["auth.py"]