comms ={
    "run": "Ejecutar las pruebas",
}

def validate(arg):
    if len(arg) != 2 : return False
    return arg[1] in comms

def get_help():
    for comm, desc in comms.items():
        print(f"- {comm} - {desc}")