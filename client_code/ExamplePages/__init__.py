from routing import router
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# App Features example: feature-pages
# Add routes here, and edit the page links in the FeaturesLayout or RoutingLayout.
PAGES = {}
ROUTING = True

PAGES["Home"] = "/"

PAGES["ExamplePages.Grid"] = "/ExamplePages/Grid"

PAGES["ExamplePages.About"] = "/ExamplePages/About"
