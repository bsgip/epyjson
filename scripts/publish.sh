#!/usr/bin/env bash
#
# Publish an epyjson release to PyPI.
#
# Usage: scripts/publish.sh [--dry-run] [--testpypi] vX.Y.Z
#
#   --dry-run   Do all the checks and build the package, but don't publish anything.
#   --testpypi  Publish to TestPyPI instead of PyPI.
#
# Run it from a checkout of the release tag (a `vX.Y.Z` tag on the commit that sets the version in pyproject.toml),
# after pushing the tag. epyjson is pure Python, so a single wheel (and the sdist) is built here.
#
# It's safe to rerun, e.g. after a failure partway through: files already published are skipped.
#
# Needs: git; uv; and a PyPI API token in UV_PUBLISH_TOKEN (a TestPyPI token with --testpypi).

set -euo pipefail

die() {
    echo "error: $*" >&2
    exit 1
}

usage() {
    sed -n '5,8p' "$0" | sed 's/^# \{0,1\}//' >&2
    exit 1
}

dry_run=false
testpypi=false
tag=""
while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run) dry_run=true ;;
        --testpypi) testpypi=true ;;
        v*) [ -z "$tag" ] || usage; tag="$1" ;;
        *) usage ;;
    esac
    shift
done
[ -n "$tag" ] || usage

for cmd in git uv; do
    command -v "$cmd" >/dev/null || die "$cmd is not installed"
done
if ! $dry_run; then
    [ -n "${UV_PUBLISH_TOKEN:-}" ] || die "set UV_PUBLISH_TOKEN to your $($testpypi && echo TestPyPI || echo PyPI) API token"
fi

cd "$(git rev-parse --show-toplevel)"

echo "== Checking the local checkout"
tag_sha=$(git rev-parse --verify --quiet "$tag^{commit}") || die "tag $tag not found (try: git fetch --tags)"
[ "$(git rev-parse HEAD)" = "$tag_sha" ] || die "HEAD isn't at $tag (try: git checkout $tag)"
[ -z "$(git status --porcelain --untracked-files=no)" ] || die "there are uncommitted changes"
version=$(sed -n 's/^version = "\(.*\)"$/\1/p' pyproject.toml | head -n 1)
[ "$tag" = "v$version" ] || die "tag $tag doesn't match the version in pyproject.toml ($version)"
git ls-remote --exit-code --tags origin "refs/tags/$tag" >/dev/null || die "tag $tag hasn't been pushed to origin"

echo "== Building"
dist=$(mktemp -d)
trap 'rm -rf "$dist"' EXIT
# Build from a clean export of the tag, so that untracked files can't end up in the package.
git archive "$tag" | tar -x -C "$dist"
uv build --quiet --out-dir "$dist/out" "$dist"
files=("$dist/out/epyjson-$version.tar.gz" "$dist/out/epyjson-$version-py3-none-any.whl")
for f in "${files[@]}"; do
    [ -f "$f" ] || die "expected $(basename "$f") to be built"
    echo "  $(basename "$f")"
done
uvx twine check --strict "${files[@]}"

# A quick test of the wheel: install it into a fresh environment and import it.
uv run --quiet --isolated --no-project --with "${files[1]}" python -c "import epyjson, epyjson.converters.opendss"

if $testpypi; then
    target="TestPyPI"
else
    target="PyPI"
fi
if $dry_run; then
    echo "== Dry run OK: epyjson $version is ready to publish to $target"
    exit 0
fi

echo
read -r -p "Publish epyjson $version to $target? This can't be undone. [y/N] " answer
[ "$answer" = "y" ] || [ "$answer" = "Y" ] || die "cancelled"

# --check-url makes reruns skip files that were already uploaded, e.g. after a partial failure.
if $testpypi; then
    echo "== Publishing to TestPyPI"
    uv publish --publish-url https://test.pypi.org/legacy/ --check-url https://test.pypi.org/simple/ "${files[@]}"
    echo "== Done: https://test.pypi.org/project/epyjson/$version/"
else
    echo "== Publishing to PyPI"
    uv publish --check-url https://pypi.org/simple/ "${files[@]}"
    echo "== Done: https://pypi.org/project/epyjson/$version/"
fi
