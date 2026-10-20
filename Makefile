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

.PHONY: ajuda verificar equipe conferir checar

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

conferir:    ## confere a estrutura da entrega (nome=equipe-1 lab=1|2|banca)
	@if [ -z "$(nome)" ]; then echo "Diga o nome da equipe: make conferir nome=equipe-1 lab=1"; exit 2; fi
	@$(PY) verificacoes/conferir_entrega.py "entregas/$(nome)" --lab "$(lab)"

checar:      ## (quem mantem o repositorio) links, templates, diagramas e tempos
	@$(PY) verificacoes/checar_repositorio.py
