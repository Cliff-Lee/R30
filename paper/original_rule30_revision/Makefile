TECTONIC ?= tectonic

.PHONY: pdf clean distclean

pdf:
	$(TECTONIC) main.tex --keep-logs

clean:
	$(RM) main.aux main.bbl main.blg main.log main.out

distclean:
	$(RM) main.aux main.bbl main.blg main.log main.out main.pdf
