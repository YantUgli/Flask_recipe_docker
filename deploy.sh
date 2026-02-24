#!/bin/bash

docker build -t 'flask-recipe' -f 'Dockerfile' .

TAG=$(date %s)
docker tag flask-recipe bryntnn/flask_recipe:$TAG
docker push bryntnn/flask_recipe:$TAG