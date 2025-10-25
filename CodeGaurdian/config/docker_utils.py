async def start_docker_container(docker):
    print(" Starting the Docker Container...")
    await docker.start()
    print(" Docker Container Started Succesfully ")

async def stop_docker_container(docker):
    print(" Stopping Docker Container...")
    await docker.stop()
    print(" Docker Contained Stopped succesfully ")