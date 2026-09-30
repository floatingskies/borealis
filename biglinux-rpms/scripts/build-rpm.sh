#!/usr/bin/bash
set -euo pipefail

# Builds one BigLinux RPM spec, on the host or inside a Fedora container.
#
# Usage:
#   ./biglinux-rpms/scripts/build-rpm.sh <spec> [--mock]
#
#   <spec>   path to a .spec file under biglinux-rpms/specs/
#   --mock   build in a Fedora container (the same path CI uses)

spec="${1:?usage: $0 <spec> [--mock]}"
mock="${2:-}"
spec="$(cd "$(dirname "$spec")" && pwd)/$(basename "$spec")"
name="$(basename "$spec" .spec)"
outdir="$PWD/results-$name"
mkdir -p "$outdir"

if [[ "$mock" == "--mock" || ! -x /usr/bin/rpmbuild ]]; then
    # Container path: identical to what .github/workflows/build-biglinux-rpms.yml runs.
    docker run --rm --privileged \
        -e SPEC="biglinux-rpms/specs/$(basename "$spec")" \
        -e MOCK_CHROOT="fedora-rawhide-x86_64" \
        -v "$PWD:/src" -v "$outdir:/results" \
        registry.fedoraproject.org/fedora:latest \
        bash -exc '
            dnf install -y mock git
            cp -r /src /work
            chmod -R a+rwX /work /results
            cd /work
            useradd builder
            usermod -aG mock builder
            su builder -c "mock -r $MOCK_CHROOT --localrepo=enable \
              --resultdir=/results --rebuild $SPEC"
        '
else
    # Host path: needs rpm-build + mock groups set up locally.
    rpmbuild --define "_rpmdir $outdir" \
        --define "_sourcedir $PWD/biglinux-rpms/sources" \
        -bb "$spec"
fi

echo "Done. RPMs in $outdir"
