#!/bin/sh
# ============================================================================
#  KNOWN_IDS in backend/tspl has three hand-kept mirrors: the rule lines in
#  udev/99-tspl-label.rules, the id inventory in that file's header, and the
#  README's printer table. This checks every entry is in all three, so an id
#  that lands in the backend alone (auto-detected, but no /dev/usb/tspl-label
#  symlink and no row telling owners it is supported) fails CI instead of
#  drifting quietly. Matches are anchored: a live rule line that jumps to
#  tspl_link, an entry inside the "Known ids" header block, and a row of the
#  printer table. A mention in prose or a commented-out rule does not count.
#
#  It also checks DPI300_IDS in install.sh against the table's 300 dpi rows:
#  the script gives every other printer a 203 dpi queue.
#
#  Run:  sh tests/ids.sh
#  SPDX-License-Identifier: MIT
# ============================================================================
set -eu
set -f   # the list holds glob patterns such as 2d84:*; never expand them
cd "$(dirname "$0")/.."
RULES=udev/99-tspl-label.rules
fails=0

# Everything between the quotes, whatever follows them on the line.
ids=$(sed -n 's/^KNOWN_IDS="\([^"]*\)".*$/\1/p' backend/tspl)
[ -n "$ids" ] || { echo "KNOWN_IDS not found in backend/tspl" >&2; exit 1; }

ok()  { printf '  ok    %-10s %s\n' "$1" "$2"; }
bad() { printf '  FAIL  %-10s %s\n' "$1" "$2"; fails=$((fails + 1)); }

# uncommented rule lines for a vendor id that jump to tspl_link
live_rules() { grep "^[^#]*idVendor}==\"$1\"" "$RULES" | grep 'GOTO="tspl_link"'; }
# the "Known ids" comment block of the rules file
header() { sed -n '/^# Known ids/,/^[^#]/p' "$RULES"; }
# the printer table, from its header row to the next blank line
table() { sed -n '/^| Printer | dpi/,/^$/p' README.md; }

for id in $ids; do
    vid=${id%%:*}; pid=${id#*:}

    # idVendor plus idProduct for an exact id; idVendor as the ONLY ATTRS key
    # for a vendor-wide one (key order, spacing and leading keys are free)
    if [ "$pid" = '*' ]; then
        if live_rules "$vid" | grep -v 'ATTRS{.*ATTRS{' | grep -q .; then
            ok "$id" "udev rule"
        else
            bad "$id" "no idVendor-only rule to tspl_link in $RULES"
        fi
    elif live_rules "$vid" | grep -q "idProduct}==\"$pid\""; then
        ok "$id" "udev rule"
    else
        bad "$id" "no idVendor+idProduct rule to tspl_link in $RULES"
    fi

    # the header inventory people read when they copy the rules file
    esc=$(printf '%s' "$id" | sed 's/[.*]/\\&/g')
    if header | grep -qE "^#[[:space:]]+$esc([[:space:]]|\$)"; then
        ok "$id" "udev header"
    else
        bad "$id" "not listed in the header of $RULES"
    fi

    # a table row: the exact id, or any product on a wildcarded vendor
    if [ "$pid" = '*' ]; then row="\`$vid"; else row="\`$id\`"; fi
    if table | grep -q -- "$row"; then
        ok "$id" "README row"
    else
        bad "$id" "no printer-table row in README.md"
    fi
done

# install.sh sets 300 dpi only for the ids in DPI300_IDS, so the exact ids on
# the table's 300 dpi rows and that list must be the same set. A 300 dpi
# printer missing from the list would get an unusable 203 dpi queue.
dpi300=$(sed -n 's/^DPI300_IDS="\([^"]*\)".*$/\1/p' install.sh)
[ -n "$dpi300" ] || { echo "DPI300_IDS not found in install.sh" >&2; exit 1; }
have=$(printf '%s\n' "$dpi300" | tr -s ' ' '\n' | sort -u)
# the backticks are the literal code spans around ids in the table
# shellcheck disable=SC2016
want=$(table | awk -F'|' '$3 ~ /^ *300 *$/ { print $4 }' \
    | grep -o '`[0-9a-f]\{4\}:[0-9a-f]\{4\}`' | tr -d '`' | sort -u)
if [ "$have" = "$want" ]; then
    ok "300 dpi" "install.sh DPI300_IDS matches the README table"
else
    bad "300 dpi" "install.sh has [$(echo "$have" | tr '\n' ' ')]; README rows [$(echo "$want" | tr '\n' ' ')]"
fi

[ "$fails" -eq 0 ] || { echo "$fails id mirror check(s) failed" >&2; exit 1; }
echo "known ids mirrored OK"
