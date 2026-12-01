# Validation notes

The three original offline HTML games are preserved, along with their source, portrait assets, documentation and applicable original tests. The new suite does not rewrite the game engines. Earlier test coverage is described in each game's README. These are historical test results, not a fresh full end-to-end run of every game in the suite.

Fresh packaging checks: `python scripts/build_all.py` and `python scripts/verify.py` validate the standalone assets, JavaScript syntax and root links. Actual Architect Academy and Repo Quest gameplay screenshots were captured from the existing game builds in a Chromium page harness using the software renderer; Chronicle's screenshot is retained from the original build. The launcher screenshot is a browser rendering of the new page. The harness is not a test of GPU performance, local-file security policies or continuous gameplay.

The original tests use Playwright and an environment-specific Chromium executable. They are optional and not part of the lightweight CI validation. No GitHub repository or public deployment was created automatically. See ASSET_RIGHTS.md before publishing.
