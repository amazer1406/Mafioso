# App Features example: routing-layout
from ._anvil_designer import RoutingLayoutTemplate
from anvil import *
from routing import router
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RoutingLayout(RoutingLayoutTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

    def open_page(self, sender, **event_args):
        open_form(sender.tag)

