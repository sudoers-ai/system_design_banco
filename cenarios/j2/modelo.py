# -*- coding: utf-8 -*-
"""As contas de capacidade para o lançamento. Rode: python3 chamados/j2.py"""

# ---- os números da ficha de requisitos (não mude)
TRANSFERENCIAS_POR_DIA = 1728000
SEGUNDOS_NO_DIA = 86400
PICO_EM_RELACAO_A_MEDIA = 10
CONSULTAS_POR_TRANSFERENCIA = 20
AVISOS_POR_TRANSFERENCIA = 2
LANCAMENTOS_POR_TRANSFERENCIA = 2
BYTES_POR_LANCAMENTO = 300
LIMITE_DO_PROVEDOR_POR_SEGUNDO = 500
MINUTOS_NO_MES = 30 * 24 * 60

# ---- as contas (algumas estão erradas)
media_por_segundo = TRANSFERENCIAS_POR_DIA / SEGUNDOS_NO_DIA
pico_por_segundo = media_por_segundo * 2
consultas_por_segundo_no_pico = media_por_segundo * CONSULTAS_POR_TRANSFERENCIA
avisos_por_segundo_no_pico = pico_por_segundo
gigabytes_por_ano = TRANSFERENCIAS_POR_DIA * BYTES_POR_LANCAMENTO * 365 / 1000000000
minutos_fora_por_mes_transferir = MINUTOS_NO_MES * (1 - 0.99)     # meta: 99,9%
minutos_fora_por_mes_consultar = MINUTOS_NO_MES * (1 - 0.999)     # meta: 99,95%
avisos_por_segundo_no_pico_10x = avisos_por_segundo_no_pico + 10
provedor_aguenta_o_pico_de_hoje = avisos_por_segundo_no_pico <= LIMITE_DO_PROVEDOR_POR_SEGUNDO
provedor_aguenta_o_pico_10x = True
avisos_parados_apos_1h_de_pico_10x = 0

if __name__ == "__main__":
    for nome, valor in list(globals().items()):
        if nome.islower() and not nome.startswith("_"):
            print("%-36s %s" % (nome, valor))
