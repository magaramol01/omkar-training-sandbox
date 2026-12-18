## docker notes 

# image, containers, registry, layers, tags

A container stores the code, dependencies and required files to run your applications, its used so you an run your files on any system irrespective of the type of system it is let it be windows, linux, macos. It is basically an instance of an image 

An image is a compiled artifact which is created using a dockerfile, this is usually pulled from a reistry or a made docker file 

like an object (container) and class (image)

A registry is a store of ready made images, when creating a docker file you can refernce these image and start adding layers to it. 

a docker image is built of layers 

application code 
dependencies 
runtime env
base os 

these are for example 4 layers, these are all cached when a docker image is made, then another docker image is made docker checks teh cache to see if the same layers are cached and can quickly build the next image, but if there is a cache miss then all subsequent layers are built and stoed to the cache


tags are used to refernce/name specific variants and versions of images in a register, you can use these to pull the image from a repositry 

eg - FROM node:20-alpine (20-alpine ) is the tag

# -p , -e and named volumes vs bind mounts

-p allows your container port and pc port to connect, for example you have your pc or something sends a request to port 8000 then it will be forwarded to port 3000 on the container then the response will be sent back the same way  docker run -p 8000:3000 image:1.0

-e is used to put in values are run time, becuase you don't want to hard code in your secret keys and other passwords so at run time you do docker run -e KEY = "password" 
so where ever your have the word KEY in the docker container itgets replaced you can also do --env-file file location to do that rather than having to type in the keys all the time at runtime

named volumes gives your containers permamnent storage so even if the container dies or stops the data is not lost, this permamnent storage is managed by docker. 
docker run -d --name omkarscontainerwithnamedvolume -v appstorage:/app nodecheck:1.0


bind mount is very similar to named volumes but instead of the permanent storage being managed by docker you mount a directory address to the container using the format below, so you can find the data on a directory on your pc.
*docker run -d --name omkarscontainer -v "(pc direcotry where you want the volume to be) : /app (<- the directory/folder in the container )" nodecheck:1.0*

# Prove that data survives containers being restarted with volumes and dosen tiwhtout volumes 

data in volumes is pemanent so if you were to remove the the container and spin up a new one with docker run the data would still be there in the, shell I tried this with a volume container with the postgres container and a volumeless postgres container, however if you do a simply container restart with the command the data still remains in the continer without the volume, it only gets wiped if the container is removed and a new container is made. 

# system df and system prune

system df shows you how much space all your containers, images, volumes and the build cache is taking

and system prune removes all the unnecessary unused/unactive things that are there, if you do -a then you can wipe all the data out it will ask you to confirm once before you do so. this is good to handle space in the system. 




