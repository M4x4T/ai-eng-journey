`docker pull imagename` install an image
`docker run imagename` run a container (if there is no images that match locally then docker automatically will pull and then run)
`docker run -d` run a container in the background without blocking cli
`docker stop {container}` stop one or more runing containers
`docker run -p{HOST_PORT}:{CONTAINER_PORT} image ` will run image an publish a containers port to the host so you can work with container locally from your computer
`docker ps` list of running containers
`docker ps -a` list of all containers exist
`docker stop {CONTAINER_ID}` stops actively running container
`docker start{CONTAINER_ID}` start a container (just in case you can run multiple containers at the same time)
`docker run --name {CONTAINER_NAME}` run and set the name of container(if you dont set the name the docker will give random name to your container)
`docker logs` показывает логи 
`docker rm` удаляет контейнер