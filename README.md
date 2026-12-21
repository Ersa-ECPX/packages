# Ersa Compute Platform packages

RPM specs, patches and small sources for the packages of the Ersa Compute Platform, built for
openSUSE Tumbleweed. Two other repositories belong to the platform: `ecp-mkosi` (the image build and the
architecture documentation) and `foundation` (the management command line, service and installer).

| Directory | Package | Source |
| --- | --- | --- |
| `recipes/core/` | Foundation and boot splash | release tag or local sources |
| `recipes/apps/` | Dialer and keyboard | pinned upstream commits |
| `recipes/services/` | Bluetooth and phone services | pinned upstream commits |
| `recipes/audio/` | Board audio profiles | pinned upstream commits |
| `recipes/boot/` | Board boot image assembly | pinned U-Boot, TF-A, imx-mkimage and checked DDR firmware |
| `recipes/kernel/` | Device kernels | pinned upstream commits and configuration |
| `recipes/firmware/` | SoC, radio and board firmware | pinned archives and license files |

`ersa-logo.svg` and `ersa-dark-logo.svg` are copies of `branding/ersa-mark-light.svg` and `ersa-mark-dark.svg` in
`ecp-mkosi`, which stays the logos' master; copy them again when the logo changes. Package descriptions say "Ersa Compute Platform"; `ECP` is only for code.

The NXP and Broadcom firmware recipes carry their license files. Review redistribution rights before including these RPMs in a public repository; building them locally does not publish the binaries.

## Building

Packages are built in an openSUSE Tumbleweed container, never on the host (a compiled package must link against the
libraries of the image it is installed in):

```sh
scripts/build-repo-podman            # all packages -> repo/ (needs podman and network access)
ONLY="ersa-boot-splash" scripts/build-repo-podman       # a subset
SOURCES_DIR=/path/to/tarballs scripts/build-repo-podman  # use local source tarballs named as each Source0
```

`scripts/build-repo` does the work inside the container: it installs each spec's build dependencies, downloads the
sources named by `Source0` URLs (`rpmdev-spectool`), runs `rpmbuild -ba` (the `foundation` spec's `%check` runs the
foundation unit tests), copies the RPMs and source RPMs to one directory, and runs `createrepo_c`. If
`GPG_PRIVATE_KEY` (and `GPG_PASSPHRASE`) are set in the environment, it signs the RPMs and writes
`repodata/repomd.xml.asc` and `ersa-ecpx.asc` (the public key). Without a key the repository is unsigned and
foundation refuses to use it (`foundation` requires a valid detached signature of `repomd.xml`).

Releasing a new `foundation`: tag `v<Version>` in the `foundation` repository, bump `Version:` and `Release:` in
`recipes/core/foundation/foundation.spec` here, push. A compiled package is updated by changing its pinned `%global commit`.

## Publishing: pkgs-compute.ersa.dev (planned, not yet run)

The packages are published at **https://pkgs-compute.ersa.dev** (GitHub Pages): a page for each package, the current signed RPM
repository, a redirect from `/wiki/` to the platform documentation site and the C++ API reference at `/wiki/api/` (the same layout as pkgs-wearables.ersa.dev).
Each upload is also kept as a GitHub release with its files, so every older version stays downloadable and the package pages
link them. The packages are built by hand in a Tumbleweed container (the CI build never worked and was removed):

```sh
scripts/build-repo-podman repo                       # every package, in a container
scripts/release-rpms r20261112 repo --draft          # a release with the RPMs; publishing it signs and publishes the site
```

Before that, whatever a spec downloads must exist (`foundation` builds the tag `v<Version>` of the `foundation` repository).

The setup (Pages source, DNS, the signing key from `scripts/make-signing-key`) and the limits are in
[docs/publishing.md](docs/publishing.md); `scripts/build-site OUTPUT` builds the same site locally (`--rpms DIR` to include a
repository). The container takes its packages from openSUSE's own servers (`OPENSUSE_MIRROR`, set by the workflow) instead of the
download.opensuse.org redirector, which once sent a runner to a mirror that was mid-sync. Tested so far: the site generator and its
tests, the signing of RPMs with a throwaway key (rpm 6), the Doxygen reference (`docs/doxygen/Doxyfile`, Doxygen 1.18 on the sources
at the pinned commits: no warnings, about 90 classes), and `scripts/build-repo` in a local container. Not run: anything on GitHub,
`createrepo_c` on the host, the older rpm signing path (Tumbleweed, Ubuntu), and a client using the repository.

The repository file `ersa.repo` it publishes turns on `gpgcheck=1` and `repo_gpgcheck=1`. The image build (`ecp-mkosi`) does not
use this repository yet: it builds the same packages into its local `mkosi.packages/` directory.

Tests: `python3 -m unittest discover -s tests`.
