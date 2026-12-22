# ==========================================================================
# Banco Sudoers - System Design e Dominio (Bloco B6) - atalhos
#
#   make ajuda      lista tudo
#
# Nada aqui e obrigatorio: todo `make` chama um script Python, e o comando
# equivalente sem make esta em docs/ferramentas.md ("Sem make").
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
PY    ?= python3
nome  ?=
lab   ?= banca
c     ?=
s     ?=

.PHONY: ajuda verificar equipe conferir checar cenario dica cenarios testar-cenarios

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Banco Sudoers - System Design e Dominio (Bloco B6)"
	@echo "  ---------------------------------------------------------------"
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-10s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Exemplos:  make equipe nome=equipe-1"
	@echo "             make conferir nome=equipe-1 lab=1"
	@echo ""

verificar:   ## confere Python, git e templates ANTES da primeira aula
	@$(PY) scripts/verificar.py

equipe:      ## cria a pasta da equipe a partir dos templates (nome=equipe-1)
	@if [ -z "$(nome)" ]; then echo "Diga o nome da equipe: make equipe nome=equipe-1"; exit 2; fi
	@$(PY) scripts/nova_equipe.py "$(nome)"

conferir:    ## confere um chamado (c=j1) ou a entrega de uma equipe (nome=equipe-1 lab=1)
	@if [ -n "$(c)" ]; then $(PY) verificacoes/motor_cenarios.py conferir "$(c)"; \
	elif [ -n "$(nome)" ]; then $(PY) verificacoes/conferir_entrega.py "entregas/$(nome)" --lab "$(lab)"; \
	else echo "Diga o que conferir: make conferir c=j1   ou   make conferir nome=equipe-1 lab=1"; exit 2; fi

cenario:     ## abre um chamado do dia a dia (c=j1; c=0 desfaz os abertos)
	@if [ -z "$(c)" ]; then echo "Diga qual: make cenario c=j1 (a lista: make cenarios)"; exit 2; fi
	@$(PY) verificacoes/motor_cenarios.py abrir "$(c)"

dica:        ## a proxima dica de um chamado aberto (c=j1; sao 3)
	@if [ -z "$(c)" ]; then echo "Diga de qual chamado: make dica c=j1"; exit 2; fi
	@$(PY) verificacoes/motor_cenarios.py dica "$(c)"

cenarios:    ## os chamados: abertos, resolvidos e dicas vistas
	@$(PY) verificacoes/motor_cenarios.py listar

checar:      ## (quem mantem o repositorio) links, templates, diagramas e tempos
	@$(PY) verificacoes/checar_repositorio.py

testar-cenarios: ## (quem mantem) cada chamado; com s=PASTA, a solucao certa passa e a errada nao
	@$(PY) tests/testar_cenarios.py "$(s)"
