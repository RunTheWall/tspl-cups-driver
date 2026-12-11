/*
 * mkras — emit a tiny synthetic CUPS raster on stdout for testing rastertotspl
 * without a printer (or any of CUPS beyond libcups).
 *
 * Two pages, 12x8 px (so rows need pad bits), 8bpp grey (W: 255=white), 300 dpi:
 *   page 1: top row black, rest white, NumCopies 1 -> packing/polarity/padding
 *   page 2: all mid-grey (128), NumCopies 4        -> halftone + device copies
 * With WIDTH DPI arguments, emit two A4-height pages with edge markers.
 * Append --trailing-empty-page to emit the first page followed by a zero-height page.
 *
 * Part of the free RTW TSPL driver — https://constly.com
 * SPDX-License-Identifier: MIT
 */
#include <cups/raster.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv)
{
    if (argc != 1 && argc != 3 && argc != 4) return 1;
    int empty_page = argc == 4 && !strcmp(argv[3], "--trailing-empty-page");
    if (argc == 4 && !empty_page) return 1;
    int a4 = argc >= 3;
    unsigned width = a4 ? atoi(argv[1]) : 12;
    unsigned dpi = a4 ? atoi(argv[2]) : 300;
    unsigned char row[1681];
    if (width == 0 || width > sizeof row) return 1;

    cups_raster_t *r = cupsRasterOpen(1, CUPS_RASTER_WRITE);
    if (!r) return 1;

    cups_page_header2_t h;
    memset(&h, 0, sizeof h);
    h.cupsWidth = width; h.cupsHeight = a4 ? 2374 : 8; h.cupsBytesPerLine = width;
    h.cupsBitsPerColor = 8; h.cupsBitsPerPixel = 8; h.cupsNumColors = 1;
    h.cupsColorSpace = CUPS_CSPACE_W;
    h.HWResolution[0] = dpi; h.HWResolution[1] = dpi;

    for (int page = 0; page < 2; page++) {
        if (page == 1 && empty_page) {
            h.cupsHeight = 0;
            if (!cupsRasterWriteHeader2(r, &h)) return 1;
            cupsRasterClose(r);
            return 0;
        }
        h.NumCopies = page == 0 ? 1 : 4;
        if (!cupsRasterWriteHeader2(r, &h)) return 1;
        for (unsigned y = 0; y < h.cupsHeight; y++) {
            if (a4) {
                memset(row, 255, width);
                if (y == 0) row[page == 0 ? 0 : width - 1] = 0;
                if (y == h.cupsHeight - 1) row[page == 0 ? width - 1 : 0] = 0;
            } else if (page == 0) {
                memset(row, y == 0 ? 0 : 255, width);
            } else {
                memset(row, 128, width);
            }
            if (cupsRasterWritePixels(r, row, width) != width) return 1;
        }
    }
    cupsRasterClose(r);
    return 0;
}
