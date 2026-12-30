# Release and package publishing

This repository uses two separate GitHub publication paths.

## GitHub Releases

The Release workflow creates downloadable source archives and a SHA-256 checksum manifest.

### First stable release

The first stable publication is created only after the full cross-platform Tests workflow succeeds for a release-marked commit on main. The Release workflow then:

1. checks out the exact commit that triggered it;
2. creates ZIP and TAR.GZ archives with a versioned top-level directory;
3. calculates SHA-256 checksums for both archives;
4. creates or updates the GitHub Release and uploads the three assets.

To prepare a release, update the version in pyproject.toml and include [release] in the final main commit message. That push starts the complete Tests matrix. Only a successful Tests run on that exact commit triggers Release; the tag is read from the version in pyproject.toml. The Release workflow is intentionally not manually dispatchable, so its normal path cannot bypass the full CI matrix.

The workflow requires contents: write so GITHUB_TOKEN can create the release and tag.

## GitHub Packages: OCI container image

GitHub Packages does not offer a Python/PyPI registry. The repository therefore publishes a Docker/OCI image to GitHub Container Registry (GHCR), which is a supported GitHub Packages format.

Image name:

~~~text
ghcr.io/hamidyaraliofficial/umber-finch-check
~~~

The container contains only the scanner entry point and the original Python scanner. It does not contain any user's Claude profile or local evidence files. It has no application network access requirement; scanner invocations should use --network none and mount evidence directories read-only.

### Publication

The Release workflow starts only after the full **Tests** workflow succeeds on a release-marked commit. GHCR publication then starts only after the Release workflow succeeds, checks out that exact released commit and derives the image version from pyproject.toml. The package workflow is intentionally not manually dispatchable: it runs only after a successful GitHub Release, checks out that exact released commit and publishes the version, main, latest and commit-SHA tags.

The workflow uses the repository-scoped GITHUB_TOKEN with packages: write. No personal access token or repository secret is required for this workflow.

### Make the first GHCR image public

GitHub creates a newly published personal-account package as **Private** by default. After the first successful package workflow:

1. Open [Hamid Yarali's Packages](https://github.com/users/HamidYaraliOfficial/packages).
2. Open the umber-finch-check package.
3. Open **Package settings**.
4. Under **Danger Zone**, select **Change visibility**.
5. Choose **Public**, type the package name and confirm.

Making a package public allows anonymous pulls. GitHub warns that a public package cannot later be changed back to private.

### Pull and run

~~~bash
docker pull ghcr.io/hamidyaraliofficial/umber-finch-check:main
~~~

See the main README for safe Linux and macOS bind-mount examples.

## Contributors and language statistics

GitHub's Contributors graph is derived from commit attribution; it is not a free-form credits list. The repository credits the original upstream author and community researchers in docs/SOURCES.md, while the current extended edition commits are attributed to Hamid Yarali.

GitHub calculates its Languages panel from tracked source files. This project keeps the dashboard's HTML, CSS and JavaScript in separate files, alongside the Python scanner, Node.js/PHP/Rust launch adapters and shell/BAT launchers. Python remains the diagnostic engine; the other launchers delegate to it.
