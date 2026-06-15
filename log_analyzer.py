with open("auth.log", "r") as file:
    logs = file.readlines()
    for line in logs:
        if "failed" in line.lower():
            print(line)