def atender(fila):
    if len(fila) == 0:
        return fila
    
    paciente = fila.pop(0)
    print(f'Atendendo {paciente}')
    return fila


def main ():
    fila = ['Ana', 'Carlos', 'Beatriz', 'João']
    print(f'Lista inicial {fila}')
    fila = atender(fila)
    print(f'Fila alterada {fila}')

main()