# App Features example: home
# Set this Form as startup and Run to explore the feature pages.
# With Routing activated, keep the generated Routing module as startup instead.
from ._anvil_designer import HomeTemplate
from routing import router
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Home(HomeTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)
