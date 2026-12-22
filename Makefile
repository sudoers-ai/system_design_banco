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
e     ?=
SIM   ?=
SOLUCOES ?=

.PHONY: ajuda verificar subir derruba limpar logs status conferir gabarito cenario dica cenarios \
	equipe checar conferir-liga testar-docs testar-conferencias testar-trilha testar-cenarios testar-sem-solucao testar-com-solucao guarda-apagar

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Banco Sudoers - System Design e Dominio (Bloco B6)"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' Makefile \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-18s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Sozinho:   make subir  ·  make conferir e=1  ·  make status  ·  make cenario c=j1"
	@echo "  Em equipe: make equipe nome=equipe-1  ·  make conferir nome=equipe-1 lab=1"
	@echo ""

verificar:   ## confere Python, git e templates ANTES de começar
	@$(PY) scripts/verificar.py

subir:       ## cria a sua pasta entregas/meu (não liga servidor nenhum)
	@$(PY) scripts/nova_equipe.py meu

derruba:     ## não há nada ligado para desligar (o seu trabalho fica)
	@echo "  Este curso não liga servidor nem container: não há nada para derrubar."

limpar:      ## apaga o SEU trabalho (entregas/meu e chamados/); pede SIM=1
	@if [ "$(SIM)" != "1" ]; then \
	  echo "  Isto apaga entregas/meu, chamados/ e o andamento dos chamados."; \
	  echo "  Nada foi apagado. Se é isso mesmo: make limpar SIM=1"; exit 1; fi
	@rm -rf entregas/meu chamados .cenarios.json
	@echo "  Apagado: entregas/meu, chamados/ e .cenarios.json. Para recomeçar: make subir"

logs:        ## não há serviços, logo não há logs
	@echo "  Este curso não tem serviços rodando. O que cada conferência diz aparece na própria tela."

status:      ## as etapas: feitas, a fazer, as que contam e as extras
	@$(PY) verificacoes/trilha.py status

gabarito:    ## este repositório não traz gabarito: como saber se está bom
	@echo "  Não há gabarito aqui: em arquitetura há mais de uma resposta certa."
	@echo "  O que confere o seu trabalho: make conferir e=N (etapas) e make conferir c=j1 (chamados)."
	@echo "  A lista para revisar antes de entregar: docs/checklist.md"

equipe:      ## cria a pasta da equipe a partir dos templates (nome=equipe-1)
	@if [ -z "$(nome)" ]; then echo "Diga o nome da equipe: make equipe nome=equipe-1"; exit 2; fi
	@$(PY) scripts/nova_equipe.py "$(nome)"

conferir:    ## confere uma etapa (e=1), um chamado (c=j1) ou uma equipe (nome=equipe-1 lab=1)
	@if [ -n "$(e)" ]; then $(PY) verificacoes/trilha.py conferir "$(e)"; \
	elif [ -n "$(c)" ]; then $(PY) verificacoes/motor_cenarios.py conferir "$(c)"; \
	elif [ -n "$(nome)" ]; then $(PY) verificacoes/conferir_entrega.py "entregas/$(nome)" --lab "$(lab)"; \
	else echo "Diga o que conferir: make conferir e=1, make conferir c=j1 ou make conferir nome=equipe-1 lab=1"; exit 2; fi

cenario:     ## abre um chamado do dia a dia (c=j1; c=0 desfaz os abertos)
	@if [ -z "$(c)" ]; then echo "Diga qual: make cenario c=j1 (a lista: make cenarios)"; exit 2; fi
	@$(PY) verificacoes/motor_cenarios.py abrir "$(c)"

dica:        ## a próxima dica de um chamado aberto (c=j1; são 3)
	@if [ -z "$(c)" ]; then echo "Diga de qual chamado: make dica c=j1"; exit 2; fi
	@$(PY) verificacoes/motor_cenarios.py dica "$(c)"

cenarios:    ## os chamados: abertos, resolvidos e dicas vistas
	@$(PY) verificacoes/motor_cenarios.py listar

checar:      ## (quem mantém o repositório) links, templates, diagramas e tempos
	@$(PY) verificacoes/checar_repositorio.py

conferir-liga: ## (opcional, com Docker) mostra o seu andamento na imagem da família da Liga
	@command -v docker >/dev/null 2>&1 || { echo "  Docker não encontrado. Este curso não precisa dele: use make status."; exit 1; }
	@FAMILIA="$$(sed -n 's/^FAMILIA=//p' liga.versao)" docker compose run --rm --user "$$(id -u):$$(id -g)" conferencia

testar-docs: ## (quem mantém) comandos, links e caminhos citados nos textos
	@$(PY) tests/conferir_docs.py

testar-conferencias: ## (quem mantém) as conferências não aprovam o que não foi feito
	@$(PY) tests/testar_conferencias.py

testar-trilha: ## (quem mantém) nada passa só por subir; com s=PASTA, a solução passa
	@$(PY) tests/testar_trilha.py "$(s)"

guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz entregas/meu e chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar checar testar-docs testar-conferencias ## (quem mantém) a prova pública, sem soluções
	@rm -rf entregas/meu chamados .cenarios.json
	@$(PY) verificacoes/autoteste.py
	@$(PY) tests/testar_trilha.py
	@$(PY) tests/testar_cenarios.py

testar-com-solucao: guarda-apagar testar-docs testar-conferencias ## (quem mantém) com SOLUCOES=PASTA, a prova completa
	@if [ -z "$(SOLUCOES)" ]; then echo "Diga onde estão: make testar-com-solucao SOLUCOES=PASTA"; exit 2; fi
	@rm -rf entregas/meu chamados .cenarios.json
	@$(PY) tests/testar_trilha.py "$(SOLUCOES)"
	@$(PY) tests/testar_cenarios.py "$(SOLUCOES)"

testar-cenarios: ## (quem mantém) cada chamado; com s=PASTA, a solução certa passa e a errada não
	@$(PY) tests/testar_cenarios.py "$(s)"
