def processar_consultas(registros):
    tempos ={}
    contagem = {}
    status = {}

    for reg in registros:
        p = reg['paciente']
        if p not in tempos:
            tempos[p] = 0
            contagem [p] = 0
        tempos[p] += reg['tempo']
        contagem[p] += 1

    for p in tempos:
        t = tempos[p]
        if t < 2:
            status[p] = 'leve'
        elif t < 5:
            status[p] = 'moderado'
        else:
            status[p] = 'critico'

    for p in tempos:
        print(f'{p} | Tempo:{tempos[p]} | Qtd: {contagem[p]} | Status: {status[p]}')

def main():

    registros =[
        {'paciente': 'Ana', 'tempo': 1},
        {'paciente': 'Ana', 'tempo': 2},
        {'paciente': 'Carlos', 'tempo': 4}

    ]

    processar_consultas(registros)

main()
