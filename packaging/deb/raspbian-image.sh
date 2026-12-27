#!/bin/sh
# ============================================================================
#  Make a Raspbian bullseye container image to build the armhf package in.
#
#    sudo sh packaging/deb/raspbian-image.sh <image-tag> [workdir]
#
#  Debian's armhf means ARMv7 and up, Raspberry Pi OS's armhf ARMv6 and up.
#  A filter built on Debian therefore crashes on a Pi 1, Pi Zero or Zero W,
#  and -march=armv6 alone does not help: the startup code and libgcc that
#  Debian links in are ARMv7 themselves. Raspbian is the same bullseye (glibc
#  2.31) rebuilt for ARMv6, and its binaries run on ARMv7 and ARMv8 as well.
#
#  Needs root, debootstrap, gpg, curl, docker and, unless the CPU runs 32-bit
#  ARM code itself, qemu binfmt handlers. PLATFORM=linux/arm/v6 labels the
#  image for docker run --platform.
#  DOCKER=podman works too, without PLATFORM (podman import has no such flag).
#  SPDX-License-Identifier: MIT
# ============================================================================
set -eu
TAG=${1:?usage: raspbian-image.sh <image-tag> [workdir]}
MIRROR=http://archive.raspbian.org/raspbian
KEY=https://archive.raspbian.org/raspbian.public.key
FPR=A0DA38D0D76E8B5D638872819165938D90FDDD2E
WORK=$(mktemp -d "${2:-/tmp}/raspbian.XXXXXX")
trap 'rm -rf --one-file-system "$WORK"' EXIT

# The mirror is plain http, so everything rests on this key: check it is the
# one we expect, and export that key alone.
mkdir -m 0700 "$WORK/gpg"
curl -fsSL --retry 3 -o "$WORK/key.asc" "$KEY"
gpg --homedir "$WORK/gpg" --batch --quiet --import "$WORK/key.asc"
gpg --homedir "$WORK/gpg" --batch --export "$FPR" > "$WORK/raspbian.gpg"
[ -s "$WORK/raspbian.gpg" ] || { echo "Raspbian key $FPR not in $KEY" >&2; exit 1; }

debootstrap --arch=armhf --variant=minbase --keyring="$WORK/raspbian.gpg" \
    bullseye "$WORK/root" "$MIRROR"
# apt inside the container needs the same key
install -m 0644 "$WORK/raspbian.gpg" "$WORK/root/etc/apt/trusted.gpg.d/raspbian.gpg"
tar -C "$WORK/root" --one-file-system -c . \
    | "${DOCKER:-docker}" import ${PLATFORM:+--platform "$PLATFORM"} - "$TAG"
