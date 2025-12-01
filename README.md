# Observability-streamlit
testing streamlit.io functionalities as fit test for Observability custom dashboard.


## How to run the streamlit App 
```
streamlit run auth.py
```


## Dockerization [WIP]

### Step 1. Create the docker image by running below command.
```
(Observability-streamlit) mam004v@m-c02dt1vvmd6n Observability-streamlit % docker build -t streamlitapp:latest .
[+] Building 347.4s (11/11) FINISHED                                                                                                                                                    
 => [internal] load build definition from Dockerfile                                                                                                                               0.1s
 => => transferring dockerfile: 37B                                                                                                                                                0.0s
 => [internal] load .dockerignore                                                                                                                                                  0.0s
 => => transferring context: 2B                                                                                                                                                    0.0s
 => [internal] load metadata for docker.io/library/python:3.9                                                                                                                      3.5s
 => [1/6] FROM docker.io/library/python:3.9@sha256:6ea9dafc96d7914c5c1d199f1f0195c4e05cf017b10666ca84cb7ce8e2699d51                                                                0.0s
 => [internal] load build context                                                                                                                                                  0.1s
 => => transferring context: 4.85kB                                                                                                                                                0.0s
 => CACHED [2/6] WORKDIR /app                                                                                                                                                      0.0s
 => [3/6] COPY --chown=app . /app                                                                                                                                                  0.1s
 => [4/6] COPY --chown=app ./requirements.txt /app/requirements.txt                                                                                                                0.0s
 => [5/6] RUN pip install --upgrade pip                                                                                                                                           16.2s
 => [6/6] RUN pip install -r requirements.txt                                                                                                                                    319.7s 
 => exporting to image                                                                                                                                                             7.4s 
 => => exporting layers                                                                                                                                                            7.4s 
 => => writing image sha256:a60816d07af5bf1528f48c03246c478a93b28d314f95b125cac5e1dfb0be0b59                                                                                       0.0s 
 => => naming to docker.io/library/streamlitapp:latest                                                                                                                             0.0s 
(Observability-streamlit) mam004v@m-c02dt1vvmd6n Observability-streamlit % 
```

### Step 2. Spin up docker container from built image - 
```
(Observability-streamlit) mam004v@m-c02dt1vvmd6n Observability-streamlit % docker run -d -p 8501:8501 streamlitapp:latest
7a355fdcea6ebb8b4040da177e52b3e1702c03598fdc94708b8231340f3256a2
(Observability-streamlit) mam004v@m-c02dt1vvmd6n Observability-streamlit % 
```

### Step 3. Validate that docker container is UP and running - 
```
(Observability-streamlit) mam004v@m-c02dt1vvmd6n Observability-streamlit % docker ps                                     
CONTAINER ID   IMAGE                                                COMMAND                  CREATED          STATUS          PORTS                    NAMES
7a355fdcea6e   streamlitapp:latest                                  "streamlit run auth.…"   41 seconds ago   Up 39 seconds   0.0.0.0:8501->8501/tcp   exciting_allen
```

### Step 4. Open `http://127.0.0.1:8501` in any of the browser and try out AD authentication in Login Page


## How the AD login page looks like 
![alt text](https://gecgithub01.walmart.com/mam004v/Observability-streamlit/blob/af6fe821ea86487b25888ed0d6ab91d5b3fcf090/AD%20auth%20login.png?raw=true)
