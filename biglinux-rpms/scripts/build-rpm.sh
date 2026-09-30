#!/usr/bin/bash
set -euo pipefail

# Builds one BigLinux RPM spec, on the host or inside a Fedora container.
# Mirrors exactly what .github/workflows/build-biglinux-rpms.yml runs:
#   1. rpmbuild -bs  -> SRPM (fetches remote Source: tarballs)
#   2. mock --chain  -> builds the SRPM in a clean fedora chroot
#
# Usage:
#   ./biglinux-rpms/scripts/build-rpm.sh <spec> [--mock]
#
#   <spec>   path to a .spec file under biglinux-rpms/specs/
#   --mock   force the container path (default when host has no rpmbuild)

spec="${1:?usage: $0 <spec> [--mock]}"
mock="${2:-}"
spec="$(cd "$(dirname "$spec")" && pwd)/$(basename "$spec")"
name="$(basename "$spec" .spec)"
outdir="$PWD/results-$name"
mkdir -p "$outdir/srpm"

fetch_sources() {
    # rpmbuild does not download remote Source: URLs by default
    # (%_disable_source_fetch). spectool (rpm-devtools) does.
    mkdir -p "$PWD/biglinux-rpms/sources"
    if command -v spectool >/dev/null 2>&1; then
        spectool -g -C "$PWD/biglinux-rpms/sources" "$spec"
    else
        # Fallback: grab every http(s) Source0..N from the spec.
        grep -E '^Source[0-9]*:\s*https?://' "$spec" | while read -r _ src; do
            url="${src#*:}"
            url="${url#//}"
            curl -fsSL "https://$url" -C - -o "$PWD/biglinux-rpms/sources/$(basename "$url")"
        done
    fi
}

if [[ "$mock" == "--mock" || ! -x /usr/bin/rpmbuild || ! -d /usr/libexec/mock ]]; then
    # Container path: identical to what CI runs.
    docker run --rm --privileged \
        -e SPEC="biglinux-rpms/specs/$(basename "$spec")" \
        -e MOCK_CHROOT="fedora-rawhide-x86_64" \
        -v "$PWD:/src" -v "$outdir:/results" \
        registry.fedoraproject.org/fedora:latest \
        bash -exc '
            dnf install -y mock git rpm-build rpm-devtools
            cp -r /src /work
            chmod -R a+rwX /work /results
            cd /work
            useradd builder
            usermod -aG mock builder
            chown -R builder /work /results
            mkdir -p biglinux-rpms/sources
            spectool -g -C biglinux-rpms/sources $SPEC
            su builder -c "rpmbuild -bs \
              --define \"_sourcedir $(pwd)/biglinux-rpms/sources\" \
              --define \"_srcrpmdir /results/srpm\" $SPEC"
            # Hermetic rebuild in the mock chroot (--chain allows
            # --localrepo, which puts just-built RPMs into the chroot repo).
            su builder -c "mock -r $MOCK_CHROOT --localrepo=enable \
              --resultdir=/results --chain /results/srpm/*.src.rpm"
        '
else
    # Host path: fetch sources, rpmbuild makes the SRPM, local mock (if in
    # the mock group) builds it; without mock, fall back to a direct build.
    fetch_sources
    rpmbuild -bs \
        --define "_sourcedir $PWD/biglinux-rpms/sources" \
        --define "_srcrpmdir $outdir/srpm" \
        "$spec"
    if id -nG "$USER" | grep -qw mock && command -v mock >/dev/null 2>&1; then
        mock -r fedora-rawhide-x86_64 --localrepo=enable \
            --resultdir="$outdir" --chain "$outdir"/srpm/*.src.rpm
    else
        rpmbuild --rebuild \
            --define "_rpmdir $outdir" \
            "$outdir"/srpm/*.src.rpm
    fi
fi

echo "Done. RPMs in $outdir"
