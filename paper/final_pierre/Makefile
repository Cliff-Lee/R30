TECTONIC ?= /tmp/tectonic

.PHONY: pdf clean

pdf:
	$(TECTONIC) main.tex --keep-logs --keep-intermediates

clean:
	rm -f main.aux main.bbl main.bcf main.blg main.log main.out main.pdf main.run.xml
