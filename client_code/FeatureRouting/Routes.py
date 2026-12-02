from routing.router import Route
from ..ExamplePages import PAGES

# New feature pages appear here automatically through the shared page list.
for form, path in PAGES.items():
    Route.create(path=path, form=form)
