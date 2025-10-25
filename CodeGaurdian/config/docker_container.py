from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from config.constants import WORK_DIR,TIMEOUT

def get_docker_container():

    # Defining the place where the code is runned i.e the docker container ( the place where it runs )
    docker_container = DockerCommandLineCodeExecutor(
        work_dir=WORK_DIR,
        timeout = TIMEOUT
    )
    return docker_container