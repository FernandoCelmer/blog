# blog

![GitHub last commit](https://img.shields.io/github/last-commit/FernandoCelmer/blog?style=flat-square)
![GitHub release](https://img.shields.io/github/v/release/FernandoCelmer/blog?style=flat-square)

Fernando Celmer's personal blog: notes on Python, Docker, RabbitMQ, AWS and backend engineering. Built with [MkDocs](https://www.mkdocs.org/) and the [mkdocs-simple-blog](https://github.com/FernandoCelmer/mkdocs-simple-blog) theme.

- **Blog**: [fernandocelmer.com/blog](https://www.fernandocelmer.com/blog)
- **Projects**: [fernandocelmer.com/blog/projects](https://www.fernandocelmer.com/blog/projects)

---

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

The site is served at <http://127.0.0.1:8000/blog/>.

## Structure

| Path | What it is |
|------|------------|
| `docs/index.md` | Home. The post list is built from the posts' front matter, so it never needs manual edits. |
| `docs/post/YYYY/MM/` | Posts and their images. |
| `docs/projects.md` | Projects page, grouped by organization. |
| `scripts/blog_macros.py` | mkdocs-macros hooks that scan the posts. |
| `overrides/` | Theme overrides. |
| `platform.toml` | Action Platform manifest: project type, release and deploy target. |

## Contributing

- Branches follow git-flow: `<kind>/<issue>[-slug]` from `develop`. Never commit on `main`, `master` or `develop`.
- Commits follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): description`.
- One commit per concern. Stage files explicitly.

## Release and deploy

A release cut from `master` publishes a GitHub release, which triggers the `Update Docs` workflow. It runs `mkdocs build` and uploads the site over FTP, using the `FTP_HOST`, `FTP_USERNAME`, `FTP_PASSWORD` and `FTP_PATH` repository secrets.

The deploy is declared in `platform.toml` as an observed `github_actions` target, so [Action Platform](https://cloud.actionplatform.io/) records each run as a deployment.
