.PHONY: tout verifie essai correctif propre
tout:
	python3 outils/construire.py
verifie:
	python3 outils/verifie_textes.py
	python3 outils/verifie.py
essai:
	cd outils && mkdir -p /tmp/etapes && python3 debut.py && python3 parcours.py
correctif:
	python3 outils/correctif.py creer $(CRYSTAL) build/pokelsen.gbc sortie/pokelsen-v1.0.1.bps
propre:
	rm -rf build
