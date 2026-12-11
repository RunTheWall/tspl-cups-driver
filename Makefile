CC       ?= cc
CFLAGS   ?= -O2 -Wall
# Portable across distros: let cups-config supply the right include/lib paths
# (Debian, Fedora/RHEL, Arch, openSUSE, Alpine all ship it with cups-devel).
CUPSCFG  := $(shell cups-config --cflags 2>/dev/null)
CUPSLIBS := $(shell cups-config --libs 2>/dev/null)
CFLAGS   += $(CUPSCFG)
# cups-config --libs gives -lcups; the raster API lives in -lcupsimage on CUPS 2.x.
LIBS     := $(if $(CUPSLIBS),$(CUPSLIBS),-lcups) -lcupsimage -lm

all: src/rastertotspl

src/rastertotspl: src/rastertotspl.c
	$(CC) $(CFLAGS) -o $@ $< $(LIBS)

tests/mkras: tests/mkras.c
	$(CC) $(CFLAGS) -o $@ $< $(LIBS)

test:   # smoke.sh builds the filter itself
	sh tests/backend.sh
	sh tests/ids.sh
	sh tests/smoke.sh
	@# the AUR check() runs this target in a container that may not have python
	@if command -v python3 >/dev/null 2>&1; then python3 tests/a4.py; \
	 else echo "-- python3 not installed: tests/a4.py skipped"; fi

clean:
	rm -f src/rastertotspl tests/mkras

.PHONY: all clean test
