# Publish tzclock-cli

GitHub Actions builds a wheel and source distribution and tests the installed packages.
On `main`, Release Please collects conventional commits in a release PR.
The release bot merges its tested version update. The tagged release workflow
publishes the tested artifacts to PyPI using Trusted Publishing.

Run **Actions → Test and release → Run workflow** with an empty release tag for a CI-only run.
To retry publication, select `main` and enter the existing release tag.
