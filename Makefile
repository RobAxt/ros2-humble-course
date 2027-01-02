DC := docker compose -f compose.yaml
AULA := -e ROS_DOMAIN_ID=25 -e ROS_LOCALHOST_ONLY=1
ROS = $(DC) exec $(ENTORNO) humble /ros_entrypoint.sh

.PHONY: configurar iniciar relanzar estado detener gpu help pruebas
.PHONY: aula entrar sim tortuga mando teclado monitor

configurar:
	bash scripts/iniciar.sh --configurar
iniciar:
	bash scripts/iniciar.sh
relanzar:
	bash scripts/iniciar.sh --force-recreate
estado:
	$(DC) ps
detener:
	$(DC) stop humble
gpu:
	bash scripts/gpu.sh

# Solo las prácticas del aula usan el dominio local 25.
aula sim mando monitor integrador grafico: ENTORNO := $(AULA)
entrar tortuga teclado: ENTORNO :=
aula entrar:
	$(DC) exec $(ENTORNO) humble bash
sim tortuga:
	$(ROS) ros2 run turtlesim turtlesim_node
mando teclado:
	$(ROS) ros2 run turtlesim turtle_teleop_key
monitor:
	$(ROS) python3 -B /curso/04_supervision/monitor.py

pruebas:
	python3 -B scripts/test_clase03.py
	python3 -B curso/04_supervision/test_estado.py
	python3 -B curso/control_x/test_eje.py
	python3 -B curso/05_integrador/test_ley.py
help:
	@cat docs/ayuda.txt

.PHONY: build nodos topicos grafico diagnostico integrador
build:
	$(DC) exec -T humble /ros_entrypoint.sh bash -c 'cd ~/ros2_ws && exec colcon build --symlink-install --base-paths src'
nodos topicos: ENTORNO := $(AULA) -T
nodos:
	$(ROS) ros2 node list
topicos:
	$(ROS) ros2 topic list -t
grafico:
	$(ROS) rqt_graph
diagnostico:
	bash scripts/diagnostico.sh
integrador:
	$(ROS) python3 -B /curso/05_integrador/control.py

.PHONY: consola
consola:
	HOST_UID=$$(id -u) HOST_GID=$$(id -g) docker compose -p curso_consola -f consola.yaml up -d --build
	docker compose -p curso_consola -f consola.yaml exec aula bash

PYTHON ?= python3
.PHONY: cheatsheet
cheatsheet:
	$(PYTHON) scripts/cheatsheet.py
	$(PYTHON) scripts/manual.py
