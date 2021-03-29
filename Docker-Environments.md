We provide Dockerfiles for you to build your own [Docker](https://www.docker.com/) images that provide environments for using GUNNS in containers.

# 'Unloaded' Image

This includes everything _except_ the GUNNS repository: 
* a linux (CentOS 7) environment
* all of the NASA Trick and GUNNS compile dependencies
* NASA Trick is built into _/home/trick_ 
* The Draw.io desktop application
* The CPPUNIT unit testing framework, as well as LCOV and Valgrind, are installed for unit testing GUNNS source code.
* The Firefox browser (for viewing LCOV outputs)

This is meant for you to map your local host _gunns/_ folder into the container at run-time.

To build this image, go to the _gunns/docker/_ folder, then:
```
$ docker build unloaded -t gunns_unloaded
```

It should take 5-15 minutes to build the image.  The image should be roughly 2.8 GB in size.

To run the image:
```
$ docker run -it -e <OS display export> -v <your gunns folder absolute path>:/home/gunns gunns_unloaded
```

where:

* _\<OS display trick\>_ is replaced with the syntax for exporting graphics to your local display, based on your local OS. See Exporting Graphics to Local Display below.
* The -v option maps your local _gunns/_ folder (given by its absolute path in your file system) to the _/home/gunns/_ folder in the container.

More notes about the image:

* Trick is built into the _/home/trick/_ folder
* Environment variable TRICK_HOME points to _/home/trick_
* _/home/trick/bin/_ is added to $PATH
* Environment variable GUNNS_HOME points to _/home/gunns_
* Draw.io can be started with this command: ```$ drawio --no-sandbox```

# 'Loaded' Image

This builds on the 'gunns_unloaded' image by installing a fresh clone of GUNNS into the image at _/home/gunns_.  It also builds the various GUNNS compiled libraries in _gunns/lib_.  This is meant for convenience when you want a complete image with GUNNS and all of its dependencies and related tools installed.

To build this image, first build the 'gunns_unloaded' image (above).  Then in the _gunns/docker_ folder:

```
$ docker build loaded -t gunns_loaded
```

This will take around 5 minutes to build, and should be roughly 3.5 GB in size.

To run the image:

```
$ docker run -it -e <OS display export> gunns_loaded
```

# Exporting Graphics to Local Display

TBD...
