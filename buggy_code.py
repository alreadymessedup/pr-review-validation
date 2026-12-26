def run_command(command):
    result = eval(command)
    file = open("output.txt", "w")
    file.write(str(result))
    return result