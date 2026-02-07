import os, sys, unittest, io, time

data_print = [
    "Porcentaje de éxito", 
    "Pruebas ejecutadas", 
    "Pruebas exitosas",
    "Pruebas falladas",
    "Pruebas que dan error",
]

def exec_test(path):
    path = os.path.abspath(path)

    # Añadimos el path al sys.path para que los import funcionen
    sys.path.insert(0, path)

    # Archivos que empiecen con test_*.py
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=path, pattern='test_*.py')

    # Ejecutamos el suite
    buffer = io.StringIO()
    runner = unittest.TextTestRunner(stream=buffer, verbosity=2)
    result = runner.run(suite)

    # Imprimir la salida
    print("Iniciando tests unitarios\n")
    time.sleep(0.5)
    print(buffer.getvalue())

    # Eliminamos el path agregado
    sys.path.pop(0)

    n_pruebas = result.testsRun
    exitos = (n_pruebas-(len(result.failures)+len(result.errors)))
    porcentaje = "error"
    try:
        if (n_pruebas != exitos):
            porcentaje = f"{(exitos/n_pruebas * 100)}%"
        else:
            porcentaje = "0%"
    except:
        pass
    
    report = {
        "output": buffer.getvalue(),  # salida formateada
        "success": result.wasSuccessful(),
        "Porcentaje de éxito": porcentaje,
        "Pruebas exitosas": exitos,
        "Pruebas ejecutadas": result.testsRun,
        "Pruebas falladas": len(result.failures),
        "Pruebas que dan error": len(result.errors),
        "skipped": len(result.skipped),
        "expected_failures": len(result.expectedFailures),
        "unexpected_successes": len(result.unexpectedSuccesses),
        "failure_details": result.failures,
        "error_details": result.errors,
    }

    return report

def print_results(results: dict):
    print("=================================================================================")
    print("\nResultados:")
    for data in data_print:
        print(f"{data}: {results.get(data)}")
    print("\n=================================================================================")
